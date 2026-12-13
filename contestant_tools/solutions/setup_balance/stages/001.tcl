# Per-scene negative slack, in Liberty time units (ps).
proc measure {} {
    set metrics {}
    foreach scene [::design::scenes] {
        foreach kind {setup hold} {
            set worst 0.0
            set total 0.0
            dict for {name pair} [::design::violating_paths $scene $kind] {
                set s [lindex $pair 0]
                set worst [expr {min($worst,$s)}]
                set total [expr {$total+$s}]
            }
            dict set metrics $scene,$kind [list $worst $total]
        }
    }
    return $metrics
}
proc undo {edits} {
    foreach edit [lreverse $edits] {
        lassign $edit inst old
        if {![::design::swap_vt $inst $old]} {error "Vt rollback failed"}
    }
}
# Only internal pins, excluding ports at either end.
proc interior {path} {
    set result {}
    foreach pt [lrange [get_property $path points] 1 end-1] {
        set pin [sta::sta_to_db_pin [get_property $pt pin]]
        if {$pin ne "NULL"} {dict set result [$pin getInst] 1}
    }
    return [dict keys $result]
}

proc candidates {} {
    set avoid {}
    set counts {}
    foreach scene [::design::scenes] {
        foreach p [::design::timing_paths $scene hold -slack_max 20 -group_path_count 1000000 -endpoint_path_count 1] {
            foreach inst [interior $p] {dict set avoid $inst 1}
        }
        foreach p [::design::timing_paths $scene setup -slack_max 0 -group_path_count 4096 -endpoint_path_count 1] {
            foreach inst [interior $p] {dict incr counts $inst}
        }
    }
    set ranked {}
    dict for {inst n} $counts {
        if {$n>=2 && ![dict exists $avoid $inst] &&
            [regexp {_ASAP7_75t_(R|L)$} [::design::master_name $inst]]} {
            lappend ranked [list $n [::design::instance_name $inst] $inst]
        }
    }
    return [lsort -integer -decreasing -index 0 [lsort -index 1 $ranked]]
}
proc accept {initial before after} {
    set better 0
    dict for {key pair} $before {
        lassign $pair w t
        lassign [dict get $after $key] nw nt
        if {[string match *,hold $key]} {
            lassign [dict get $initial $key] w0 t0
            if {$nw<min(0,$w0-0.5) || $nt<1.01*$t0} {return 0}
        } else {
            lassign [dict get $initial $key] w0 t0
            if {$nw<1.01*$w0 || $nt<$t} {return 0}
            # Equal relative weights for setup TNS and WNS.
            if {$nw<$w && ($nt-$t)/max(0.001,-$t) <= ($w-$nw)/max(0.001,-$w)} {return 0}
            if {$nt>$t+0.1} {set better 1}
        }
    }
    return $better
}
proc run {} {
    set initial [measure]
    set before $initial
    puts "setup input $initial"
    foreach limit {32 1024 2048} {
        set edits {}
        set ranked [candidates]
        foreach item $ranked {
            lassign $item count name inst
            set old [lindex [split [::design::master_name $inst] _] end]
            if {[::design::swap_vt $inst SL]} {lappend edits [list $inst $old]}
            if {[llength $edits]>=$limit} break
        }
        if {![llength $edits]} break
        set after [measure]
        set keep [accept $initial $before $after]
        puts "setup trial [llength $edits] support=[lindex $ranked 0 0] keep=$keep $after"
        if {!$keep} {
            undo $edits
            break
        }
        set before $after
    }
}
run
