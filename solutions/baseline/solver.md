# Baseline

## 問題描述

要知道一個方案改善了多少，先要知道原始設計的表現。Baseline 用未經最佳化的官方 post-CTS 設計當起點，讓方案以同一組時序、功耗與電氣規則數據比較改善幅度。

## 背景知識補充

- **Baseline 指標**：官方原始設計經評測後的數值，用於正規化 setup、功耗與電氣規則違規。
- **Runtime 中性**：沒有可用的 Baseline tool／flow runtime，因此這兩項不加分也不扣分，不能用來比較速度。

## High-level 演算法流程圖

| 參考結果流程 |
| :---: |
| 輸入：官方 post-CTS DEF／Verilog |
| ↓ |
| [① 保持原始設計](#step-keep-design) |
| ↓ |
| [② 取得官方評測指標](#step-reference-metrics) |
| ↓ |
| [③ 產生六案對照報表](#step-report) |

<a name="step-keep-design"></a>

### ① 保持原始設計

不調整 buffer、cell 或連線。原始設計直接用來取得評測指標，避免把任何最佳化效果算進基準。

<a name="step-reference-metrics"></a>

### ② 取得官方評測指標

主辦方對原始設計做 global routing、估算線路寄生，再取得 MCMM 時序、功耗及電氣規則數據。此目錄保存官方 `baseline.csv` 的結果；本地 `run.sh` 不會重跑。

<a name="step-report"></a>

### ③ 產生六案對照報表

用官方數據和暫定評分設定重建[六案報表](runs/20261211T133252/report.md)，六案各權重 1，Runtime 採中性處理。這是供內部比較的參考資料，不是可提交的 solver。
