source $::env(MCMM_CONFIG)
set_thread_count $::env(NUM_CORES)
source [file join $::env(PLATFORM_DIR) util liberty_suppressions.tcl]
source [file join $::env(PLATFORM_DIR) util libraries.tcl]
# Technology LEF and hard-macro files come from benchmark.json through run_submission.py.
proc env_paths {name} {
    if {![info exists ::env($name)] || $::env($name) eq ""} { return {} }
    return [split $::env($name) :]
}
set tech_lef [file join $::env(PLATFORM_DIR) lef asap7_tech_1x_201209.lef]
if {[llength [env_paths TECH_LEF]]} { set tech_lef $::env(TECH_LEF) }
set macro_lefs [env_paths ADDITIONAL_LEFS]
set macro_libs [env_paths ADDITIONAL_LIBS]
read_lef $tech_lef
foreach lef [list asap7sc7p5t_28_R_1x_220121a.lef \
                  asap7sc7p5t_28_L_1x_220121a.lef asap7sc7p5t_28_SL_1x_220121a.lef] {
    read_lef [file join $::env(PLATFORM_DIR) lef $lef]
}
foreach lef $macro_lefs { read_lef $lef }
foreach corner {TC BC WC} {
    foreach lib $corner_libs($corner) { read_liberty $lib }
}
# Macro Liberty is characterized at one corner, so one read serves every scene.
foreach lib $macro_libs { read_liberty $lib }
read_def $::env(INPUT_DEF)
if {[[ord::get_db_block] getName] ne $::env(DESIGN_NAME)} { error "Top module mismatch" }
proc scene_corner {scene} {
    if {[info exists ::scenario_corner($scene)]} { return $::scenario_corner($scene) }
    return $scene
}
set scenes {TC BC WC}
if {[info exists mcmm_scenes]} { set scenes $mcmm_scenes }
set loaded_modes {}
foreach scene $scenes {
    set corner [scene_corner $scene]
    set mode $scenario_mode($scene)
    if {![dict exists $loaded_modes $mode]} {
        read_sdc -mode $mode $scenario_sdc($scene)
        dict set loaded_modes $mode $scenario_sdc($scene)
    } elseif {[dict get $loaded_modes $mode] ne $scenario_sdc($scene)} {
        error "Conflicting SDC files for mode $mode"
    }
    set_mode $mode
    foreach clk [all_clocks] {
        if {![get_property $clk is_virtual]} { set_propagated_clock $clk }
    }
    define_scene $scene -mode $mode -liberty [concat $corner_libs($corner) $macro_libs]
}
if {"TC" in $scenes} { set_scene TC } else { set_scene [lindex $scenes 0] }
# Clock protection and MCMM loading adapted from evaluator/internal/evaluation.tcl.
proc physical_only {} {
    set result {}
    foreach master [[ord::get_db] getLibs] {
        foreach cell [$master getMasters] {
            set signal 0
            foreach pin [$cell getMTerms] {
                if {[$pin getSigType] ni {POWER GROUND}} { set signal 1 }
            }
            if {!$signal} { lappend result [$cell getName] }
        }
    }
    return $result
}
