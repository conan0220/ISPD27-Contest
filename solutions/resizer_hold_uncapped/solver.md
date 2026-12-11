# Resizer Hold Uncapped

## 問題描述

有迭代上限的 Resizer 在 Nyuzi 掃完第一批 hold 違規後，仍有不少違規，卻因已超過門檻而沒有進入下一輪。本方案保留原本的 setup 流程，只放寬 hold 的兩個迭代門檻，檢驗讓 Resizer 多修幾輪能否降低剩餘的 Hold TNS。

## 背景知識補充

- **Hold TNS**：所有違反 hold 的端點，其負 slack 加總。越接近 0 越好；評分有容許值，所以扣分為 0 不代表每個端點都已修好。
- **Hold 迭代門檻**：這個版本用 `max_iterations` 和 `max_passes` 檢查是否還能開始下一輪；不是每修一個端點就立刻截停。本方案停用前者、把後者設得足夠高，讓兩者在實驗中不會提前叫停；buffer、面積和評測時間仍有限制。

## High-level 演算法流程圖

| 演算法流程 |
| :---: |
| 輸入：post-CTS 設計、時序約束與 cell library |
| ↓ |
| [① 保護 clock tree，先修電氣規則](#step-prepare) |
| ↓ |
| [② 用原本的策略修 setup](#step-setup) |
| ↓ |
| [③ 放寬迭代門檻，多輪修 hold](#step-hold) |
| ↓ |
| [④ 合法化並輸出 DEF／Verilog](#step-output) |
| ↓ |
| [⑤ 交由官方 evaluator 重新評測](#step-evaluate) |

<a name="step-prepare"></a>

### ① 保護 clock tree，先修電氣規則

載入設計與時序資料，保護 clock tree 並記錄原狀。用 placement 估算線路寄生，再用 `repair_design` 處理電氣規則違規，讓 setup 階段從修過的設計開始。

<a name="step-setup"></a>

### ② 用原本的策略修 setup

更新寄生估算後，沿用對照組的 setup 策略與 500 次迭代上限。Resizer 可試換 Vt、調整 cell 或加 buffer；修過的設計接著交給 hold 階段。

<a name="step-hold"></a>

### ③ 放寬迭代門檻，多輪修 hold

Resizer 針對剩餘的 hold 違規嘗試插入 buffer，延後太早到達的資料，同時保留原有的 setup 保護。如果還有可修的違規，可以進入下一輪；提高迭代門檻並不取消 buffer 等限制。

<a name="step-output"></a>

### ④ 合法化並輸出 DEF／Verilog

合法化放置並檢查結果，再比對 clock tree 與 clock sink 的位置是否改變。若時鐘快照不符就報錯；通過才輸出 DEF 與 Verilog。

<a name="step-evaluate"></a>

### ⑤ 交由官方 evaluator 重新評測

這一步在 solver 之外：evaluator 對輸出的設計做 global routing、更新寄生估算，再做合法性檢查和 MCMM 跑分。[六案報表](runs/20261211T104552/report.md)中，Nyuzi 的 BC Hold TNS 仍有 −0.0170 ns，但六案的 hold 扣分均為 0。這個方案使用內建 Resizer，僅供研究對照，不可提交競賽。
