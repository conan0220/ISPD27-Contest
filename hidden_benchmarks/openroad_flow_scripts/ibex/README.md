# Ibex (ASAP7)

| Field | Value |
|---|---|
| Source | [OpenROAD-flow-scripts ASAP7 Ibex](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts/blob/master/flow/designs/asap7/ibex/config.mk) |
| Type / top | RISC-V CPU / `ibex_core` |
| DEF components | 21,355 total; 20,549 core cells excluding physical-only types |
| Clock | `core_clock`, 900 ps |
| Stage | Post-CTS, before post-CTS timing repair and global routing |
| Timing constraints | Functional ORFS SDC reused for BC/FF, TC/TT and WC/SS; no scan scene |
| Files | `input.def`, `input.v`, `mcmm.tcl`, `sdc/` |
| Provenance | Exact RTL, build arguments, and image digest in [source/](source/) |
| Verification | The matching DEF-canonical Verilog companion was checked for equivalence; frozen input hashes are in `SHA256SUMS` |

External validation design, not an official ISPD27 hidden benchmark.

The frozen DEF and Verilog are generated derivatives of lowRISC Ibex, upstream commit `77d801001554cce8fe69e742e96539eecbe74425` as recorded in the source image. The original authors’ notices and Apache-2.0 license are retained in [the corresponding RTL](source/ibex_sv/). See [build provenance](source/README.md).
