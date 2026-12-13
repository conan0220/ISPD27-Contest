# 跨情境修補短路徑

## 定義問題情境

```text
FF.Q ───→ 短資料分支 ──→ D 或 SI，附近無成對空位
FF.Q ───→ 組合閘 ──────→ 鎖存器 D
控制訊號 ──────────────→ RESETN 或 SETN
```

同一設計可同時有大量小幅 Hold 違規及少量極短路徑，分別造成 TNS、WNS 扣分。應區分一般資料、控制解除及鎖存器前的組合邏輯，保留其他情境的 Setup 餘裕。

## 設計對應解法

使用 `hold_finish` 已驗證的六階段。沿用既有 setup_balance 的工作點，按序用 hold_depth、hold_inputs、hold_spill 補資料分支，hold_release 處理解除檢查，hold_split 使用附近成對的分散空位。接著執行兩種處理。

1. [hold_reach](../hold_reach/solution.md) 只在估計仍有扣分時逐層擴大空位搜尋，保留一對合法位置後再變動接線。
2. [hold_latch](../hold_latch/solution.md) 沿鎖存器 D 的 Hold 違規路徑回查有裕量的普通組合邏輯輸入，僅在資料腳前加延遲。

全部案例從原始輸入走相同八階段，不讀回任何評測輸出。各階段在同一程序按修改後的時序重新判斷，最後只輸出一次。

## 解法的接受條件

每個 Hold 階段皆以該階段入口為準，限制每情境 placement Setup WNS、TNS 負值幅度各至多增加 1%，無違規維持無違規。擴大搜尋必須使估計 Hold 扣分降低，各情境超標量不增加。鎖存器修補必須降低目標負裕量且不能惡化各情境全域 Hold WNS 或 TNS。各階段失敗時復原該批改動，細節見對應解法。

正式結果另與 hold_finish 比對布線後各情境的 Setup WNS 和 TNS。採用條件為同一批原始六案全數通過合法性、等價與執行檢查，且每案原始 score JSON 的 components.hold_penalty 個別精確為零。
