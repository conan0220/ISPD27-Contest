# Resizer Setup & Hold Uncapped

## 問題描述

上一組已放寬 hold 修復門檻，但 setup 仍有 500 次最佳化迭代上限。這組在相同的 hold 流程下額外放寬 setup，觀察剩餘 setup／hold 違規能改善多少，以及是否值得增加執行時間。

## 背景知識補充

- **Setup 與 hold 修復**：Setup 修「資料到太晚」，hold 修「資料到太早」。先修 setup，再修 hold，避免兩者分開比較時忽略彼此的影響。
- **兩道迭代門檻**：Setup 的 `max_iterations` 限制全程迭代數，`max_passes` 限制同一 endpoint 的嘗試。這組取消前者，將後者調高到實務上不構成限制；仍保留電路面積、buffer、合法性及評測時間等限制。
- **對照組**：`resizer_hold_uncapped` 已放寬 hold 的迭代門檻。這組保留同一 hold 設定，只改 setup 的兩道門檻。

## High-level 演算法流程圖

| 演算法流程 |
| :---: |
| 輸入：post-CTS 設計、library 與時序約束 |
| ↓ |
| [① 保護時鐘並修電氣規則](#step-1) |
| ↓ |
| [② 放寬迭代門檻，進行 setup 修復](#step-2) |
| ↓ |
| [③ 沿用放寬門檻的 hold 修復](#step-3) |
| ↓ |
| [④ 合法化，交給官方 evaluator](#step-4) |

### Step 1

**保護時鐘並修電氣規則。** 載入設計、保護 clock tree，並根據 placement 估算寄生與修復電氣規則違規。修過的設計成為 setup 的起點。

### Step 2

**放寬迭代門檻，進行 setup 修復。** 沿用既有的 Vt swapping、upsizing、pin swapping 和 buffering 順序，只取消全程迭代上限，並把單一 endpoint 的嘗試上限設得足夠高。Resizer 仍可因無法繼續改善或碰到其他保護條件而停止。

### Step 3

**沿用放寬門檻的 hold 修復。** 以 step 2 產生的設計為輸入，依對照組的 hold 設定插入 buffer，延後太早到達的資料。保留原本的 setup 保護與 buffer 限制。

### Step 4

**合法化，交給官方 evaluator。** Solver 合法化放置、比對時鐘快照後輸出 DEF／Verilog。Evaluator 另做 global routing、合法性檢查與 MCMM 跑分，再與只放寬 hold 的[六案報表](../resizer_hold_uncapped/runs/20261211T104552/report.md)比較。這是研究用對照，不是可提交的 solver。
