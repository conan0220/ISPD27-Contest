# hold_release

## 定義問題情境

```text
解除控制來源 ──> 組合邏輯 ─┬──> FF/RESETN 或 FF/SETN
                         └──> 其他負載
時鐘樹 ─────────────────────> FF/CLK
```

非同步控制腳的解除時間檢查也可能出現在 Hold 報表。收集各情境 slack <5 ps 的 RESETN、SETN，給繞線前後的偏差預留 5 ps。若任一情境 setup 類檢查 slack ≤70 ps，排除該腳。

## 設計對應解法

依最負 slack 優先，只有輸入腳和網路皆為一般訊號、已放置且未設禁止改動的 DFF 或 SDF 才是候選。每次在接收端支線加一顆非反相 BUFx2 R，原暫存器、時鐘、訊號來源與其他負載不變。沿用 [hold_spill](../hold_spill/solution.md) 的空位規則。至多四輪，重算候選，無可改動時停止。

## 解法的接受條件

以各情境控制腳的 `max(0, 5 ps − slack)` 總和度量 Hold 風險。每批重估寄生後須嚴格降低風險，且相對上一狀態，各情境 Hold WNS、TNS 負值幅度與估計 Hold 扣分皆不得增加。Setup WNS、TNS 違規量相對 stage 入口各至多增加 1%，原為零維持零。否則還原整批、停止。正式分數以繞線後 JSON 為準。
