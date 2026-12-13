# Load once, run ordered stages in one process, and write only the final design.
set runtime $::env(SLA_RUNTIME)
source [file join $runtime load.tcl]
source [file join $runtime api.tcl]
proc run_pipeline {root manifest} {
    set i 0
    set stages {}
    foreach line [split $manifest "\n"] {
        lassign [split $line "\t"] name file
        lappend stages [list [incr i] $name ::pipeline_stage_$i [file join $root $file]]
    }
    set previous_end {}
    set measurements {}
    foreach item $stages {
        lassign $item i name scope file
        set start [clock clicks -microseconds]
        namespace eval $scope [list source $file]
        set end [clock clicks -microseconds]
        set handoff [expr {$previous_end eq {} ? 0 : $start - $previous_end}]
        lappend measurements [list $i $name $handoff [expr {$end - $start}]]
        set previous_end $end
    }
    foreach record $measurements {
        lassign $record i name handoff elapsed
        puts "PIPELINE_STAGE index=$i name=$name pid=[pid] us=$elapsed handoff_us=$handoff"
    }
}
run_pipeline [file dirname $runtime] $::env(SLA_STAGES)
write_def $::env(OUTPUT_DEF)
write_verilog -remove_cells [physical_only] $::env(OUTPUT_VERILOG)
