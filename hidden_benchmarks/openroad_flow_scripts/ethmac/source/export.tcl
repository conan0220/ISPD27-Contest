read_db /work/results/asap7/ethmac/holdout/4_1_cts.odb
write_def /work/export/ethmac.def
set block [ord::get_db_block]
set physical [list]
foreach lib [[ord::get_db] getLibs] {
  foreach m [$lib getMasters] {
    if {[$m isFiller] || [$m getType] in {CORE_WELLTAP CORE_SPACER CORE_ENDCAP}} { lappend physical [$m getName] }
  }
}
write_verilog -remove_cells $physical /work/export/ethmac.v
puts "TOTAL_INSTANCES [llength [$block getInsts]]"
exit
