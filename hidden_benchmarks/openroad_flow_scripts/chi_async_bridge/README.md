# CHI async bridge (ASAP7)
 
| Field | Value |
|---|---|
| Source | [OpenROAD Flow Scripts](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts/tree/04b48927974a6dc4a3a85e4dd5a085682ff72d0d/flow/designs/asap7/chi_async_bridge), public small variant |
| RTL | XiangShan asynchronous CHI bridge model; licence and provenance are bundled |
| DEF components | 25432 total; 24292 excluding physical-only cells |
| Clocks | clk: 290 ps; noc_clk: 1021 ps |
| MCMM | Functional at BC, TC and WC; no scan scene |
| CDC constraints | Both asynchronous clocks, crossing max delays, hold exclusions, and resolved synchronizer hop budgets retained |
| Generation | ASAP7 post-CTS ODB exported to DEF; matching flat companion formally proved against the original hierarchical export after pinned-tool flattening. Skipped post-CTS timing repair and routing. |
| ORFS image | `sha256:d087fe1fe07087028145424af9a9c61b7ce5ae78619705ba92341b843570563a` |
| Scope | Local holdout, not an official ISPD27 hidden design |

Checksums record the frozen evaluator inputs. Evaluation scores are not maintained in this file.

The matching synthesizable SystemVerilog, including original component notices, is in `rtl/`. It is provided as source provenance and is not an evaluator input.
