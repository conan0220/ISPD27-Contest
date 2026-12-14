read_db /work/results/asap7/ibex/holdout/4_1_cts.odb
write_def /work/export/ibex.def
write_verilog /work/export/ibex.v
set block [ord::get_db_block]
set n [llength [$block getInsts]]
set cells 0
foreach inst [$block getInsts] {
  set master [$inst getMaster]
  if {[$master isCore] && ![$master isBlock] && ![$master isPad] && [$master getType] ni {CORE_WELLTAP CORE_SPACER CORE_ENDCAP}} { incr cells }
}
puts "IBEX_TOTAL_INSTANCES $n"
puts "IBEX_CORE_CELLS_EXCL_PHYSICAL $cells"
exit
