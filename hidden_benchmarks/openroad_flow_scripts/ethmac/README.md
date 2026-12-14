# Ethernet MAC：ORFS ASAP7 post-CTS 本地盲測

| 項目 | 說明 |
|---|---|
| 上游 | [OpenROAD Flow Scripts 的 ASAP7 ethmac](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts/tree/master/flow/designs/asap7/ethmac) |
| 類型 | Ethernet MAC；與本地 CPU、影像及 AI 加速器來源不同 |
| 規模 | 61,057 個 DEF components（含 CTS 與實體元件） |
| 時脈 | Wishbone 1000 ps、Ethernet TX／RX 各 300 ps；保留對應 virtual clocks 與 exclusive clock groups |
| 模式與角落 | Functional only；BC／TC／WC 使用比賽對應 library，沿用同一份 post-CTS SDC；不是 scan |
| 輸入 | 從同一份 ORFS `4_1_cts.odb` 匯出 DEF 和邏輯 Verilog；保留上游時脈和 I/O 約束 |
| 重現設定 | 固定 ORFS image `sha256:333e028f8fdc45158043069b5e61404ec8e3c19d02d6db888c26f3b0d23fc59b`（映像內無 Git metadata）、OpenROAD `unknown`、4 threads、`SKIP_CTS_REPAIR_TIMING=1` |
| 用途 | 本地封存 holdout，非 ISPD27 官方 Hidden |
Generated from a post-CTS database; the evaluator input package is the DEF, Verilog, and SDC, not the database checkpoint.

本目錄的 DEF／Verilog 為 OpenCores ethmac 的生成衍生檔。原始著作權聲明與免責條款保留於 [對應 RTL](source/ethmac/)，另附 [LGPL 2.1 全文](source/LGPL-2.1.txt) 與 [建置來源](source/README.md)。
