# Research-only test: relax setup iteration gates while keeping the uncapped hold flow.
source $::env(AB_LOADER)
protect_clocks
set_dont_use {*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG* DFF*}
set initial_clock [clock_snapshot]
estimate_parasitics -placement
repair_design
# Identical snapshot boundary as in export_snapshot.tcl.
estimate_parasitics -placement
# Defaults as specified by the current public evaluator (large cases use 100%).
set bl {}
if {$::env(AB_BUFFER_PERCENT) ne ""} { set bl [list -max_buffer_percent $::env(AB_BUFFER_PERCENT)] }
repair_timing -setup -sequence "vt_swap sizeup swap buffer" -skip_gate_cloning \
    -skip_buffer_removal -skip_last_gasp -repair_tns 100 -max_iterations -1 -max_passes 2000000000 {*}$bl -verbose
# Hold has no off-switch for max_passes; make this threshold non-binding.
repair_timing -hold -max_iterations -1 -max_passes 2000000000 {*}$bl -verbose
detailed_placement
check_placement -verbose
if {[clock_snapshot] ne $initial_clock} {error "Clock tree or sink placement changed"}
write_def $::env(OUTPUT_DEF)
write_verilog -remove_cells [physical_only] $::env(OUTPUT_VERILOG)
