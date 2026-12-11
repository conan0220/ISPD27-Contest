# Official Resizer

## 問題描述

只跟未優化的 Baseline 比，無法知道新方法有沒有優於現成工具。這份方案保存主辦方的 OpenROAD Resizer 結果，作為評估分數、執行時間與平均位移的共同對照。

## 背景知識補充

- **OpenROAD Resizer**：修復電氣規則與時序違規的內建工具；例如調整 cell 或插入 buffer。
- **Reference runtime**：主辦方使用 8 threads 量測的 tool／flow 時間。評分時用它作為其他方案的速度基準。
- **Buffer 上限**：限制時序修復能加入的 buffer 數。官方 Nyuzi、CoralNPU 參考跑分將比例設為 100%，其餘四案用 OpenROAD 預設值。

## High-level 演算法流程圖

| 官方參考結果流程 |
| :---: |
| 輸入：官方 post-CTS 設計 |
| ↓ |
| [① 保護 clock tree，修復設計與時序](#step-repair) |
| ↓ |
| [② 合法化並取得 MCMM 指標](#step-evaluate) |
| ↓ |
| [③ 用官方結果產生對照報表](#step-report) |

<a name="step-repair"></a>

### ① 保護 clock tree，修復設計與時序

在保護 clock tree 的前提下，先估算 placement 寄生並修復電氣規則。再由 Resizer 按參考流程修 setup、hold，輸出調整過的設計。

<a name="step-evaluate"></a>

### ② 合法化並取得 MCMM 指標

官方流程將放置合法化，再做 global routing 和寄生估算，檢查合法性並取得 MCMM 指標。結果保存在官方 `resizer.csv`，執行時間來自官方 `runtimes.json`。

<a name="step-report"></a>

### ③ 用官方結果產生對照報表

匯入已發布的指標與 runtime，按暫定評分設定重建[六案報表](runs/20261211T133252/report.md)，六案各權重 1。這份目錄只保存參考結果；本地 `run.sh` 不會重跑 Resizer，也不是可提交的 solver。
