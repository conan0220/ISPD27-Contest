# Stage authors use this namespace for queries and in-memory edits.
namespace eval ::design {
    variable dirty 1
    variable groups {}
    variable loaded_groups 0
    variable logical {}
    variable known_cells 0
}

proc ::design::scenes {} { return $::scenes }

# Call after custom topology edits; cached logical instance handles may be stale.
proc ::design::timing_changed {} {
    set ::design::dirty 1
    set ::design::known_cells 0
    set ::design::logical {}
}

proc ::design::ensure_timing {} {
    variable dirty
    if {$dirty} {
        uplevel #0 [list source $::mcmm_rc_file]
        estimate_parasitics -placement
        set dirty 0
    }
}

proc ::design::timing_paths {scene kind args} {
    if {$kind ni {setup hold}} { error "Expected setup or hold, got: $kind" }
    if {$scene ni [scenes]} { error "Unknown timing scene: $scene" }
    ensure_timing
    return [find_timing_paths -scenes $scene -path_delay [expr {$kind eq "setup" ? "max" : "min"}] {*}$args]
}

proc ::design::violating_paths {scene kind} {
    set worst {}
    foreach path [timing_paths $scene $kind -group_path_count 1000000 -endpoint_path_count 1 -slack_max 0] {
        set slack [get_property $path slack]
        if {$slack >= 0} { continue }
        set endpoint [get_full_name [get_property $path endpoint]]
        if {![dict exists $worst $endpoint] || $slack < [lindex [dict get $worst $endpoint] 0]} {
            dict set worst $endpoint [list $slack $path]
        }
    }
    return $worst
}

proc ::design::name_key {name} {
    return [string map [list {\[} {[} {\]} {]}] $name]
}

proc ::design::path_cells {path} {
    set names {}
    foreach point [get_property $path points] {
        foreach cell [get_cells -quiet -of_objects [get_property $point pin]] {
            lappend names [name_key [get_full_name $cell]]
        }
    }
    return $names
}

proc ::design::instances {} { return [[ord::get_db_block] getInsts] }
proc ::design::instance_name {inst} { return [name_key [$inst getName]] }
proc ::design::master_name {inst} { return [[$inst getMaster] getName] }

proc ::design::protected {inst} {
    if {[$inst getPlacementStatus] ne "PLACED" || [$inst isDoNotTouch] || [[$inst getMaster] isBlock]} { return 1 }
    foreach pin [$inst getITerms] {
        set net [$pin getNet]
        if {[[$pin getMTerm] getSigType] eq "CLOCK"
            || ($net ne "NULL" && [$net getSigType] eq "CLOCK")} { return 1 }
    }
    return 0
}

proc ::design::pin_signature {master} {
    set pins {}
    foreach p [$master getMTerms] { lappend pins [list [$p getName] [$p getIoType] [$p getSigType]] }
    return [lsort $pins]
}

proc ::design::replacement {master new} {
    variable groups
    variable loaded_groups
    if {!$loaded_groups} {
        set f [open [file join $::env(SLA_RUNTIME) asap7_equivalent_cell_list.csv] r]
        try {
            set group 0
            while {[gets $f line] >= 0} {
                foreach item [split $line ,] { dict set groups [string trim $item] $group }
                incr group
            }
        } finally { close $f }
        set loaded_groups 1
    }
    set old [$master getName]
    if {![dict exists $groups $old] || ![dict exists $groups $new]
        || [dict get $groups $old] != [dict get $groups $new]} { return {} }
    set target [[ord::get_db] findMaster $new]
    if {$target eq "NULL" || [$target getWidth] != [$master getWidth]
        || [$target getHeight] != [$master getHeight]
        || [pin_signature $target] ne [pin_signature $master]} { return {} }
    return [lindex [get_lib_cells -quiet */$new] 0]
}

# Same-footprint Vt replacement. Return 1 on change, 0 for an ineligible cell.
# Save the old master name and replace back through this API for an explicit rollback.
proc ::design::swap_vt {inst vt} {
    if {$vt ni {R L SL}} { error "Unknown Vt: $vt" }
    if {[protected $inst]} { return 0 }
    set master [$inst getMaster]
    if {![regexp {^(.+_ASAP7_75t_)(R|L|SL)$} [$master getName] -> prefix old_vt]
        || $old_vt eq $vt} { return 0 }
    set new $prefix$vt
    foreach pattern {*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*} {
        if {[string match $pattern $new]} { return 0 }
    }
    variable targets
    set key [list [$master getName] $new]
    if {![info exists targets($key)]} { set targets($key) [replacement $master $new] }
    if {$targets($key) eq {}} { return 0 }
    variable logical
    variable known_cells
    if {!$known_cells} {
        foreach cell [get_cells -hierarchical -quiet *] {
            set name [name_key [get_full_name $cell]]
            if {[dict exists $logical $name]} { error "Ambiguous STA instance name: $name" }
            dict set logical $name $cell
        }
        set known_cells 1
    }
    set name [instance_name $inst]
    if {![dict exists $logical $name]} { error "Missing STA instance: $name" }
    set loc [$inst getLocation]
    set orient [$inst getOrient]
    replace_cell [dict get $logical $name] $targets($key)
    if {[master_name $inst] ne $new || [$inst getLocation] ne $loc || [$inst getOrient] ne $orient} {
        error "Replacement failed or moved instance: $name"
    }
    set ::design::dirty 1
    return 1
}
