# Corresponding source and build provenance

The RTL and ORFS configuration here were extracted unchanged from the exact image in `image-id.txt`. Restore `ethmac/` to `flow/designs/src/ethmac/` and `orfs_config/` to `flow/designs/asap7/ethmac/` in that image's ORFS checkout if rebuilding independently. In the image, bind a fresh build workspace as `/work`, place `build.sh` and `export.tcl` there, and run `bash /work/build.sh`. The target is `4_1_cts.odb` without post-CTS timing repair; conversion to contest input and constraints is described in the benchmark README. The bundled DEF/Verilog/SDC are the exact evaluated inputs; a rebuild need not be byte-identical.

The RTL directory retains its original notices and license. The ORFS build configuration is accompanied by `LICENSE_BUILD_RUN_SCRIPTS`. Files here are for reproducibility and are not loaded by the evaluator.
