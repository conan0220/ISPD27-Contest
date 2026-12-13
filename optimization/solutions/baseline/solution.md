# Baseline

## 定義問題情境

比較優化前後的改善幅度，需要有同一個未優化起點。Baseline 保存官方 post-CTS 原始設計的時序、功耗和電氣規則數據，供其他方案比較。

## 設計對應解法

保持官方 DEF／Verilog 不變，不調整 buffer、cell 或連線。使用主辦方對原始設計做 global routing、寄生估算與 MCMM 評測後發布的 `baseline.csv`，不另跑優化流程。

## 驗證並決定是否保留

這是參考方案，不試做改動，也不需要接受或回滾。以官方指標和暫定評分設定做為比較基準。因沒有可用的 Baseline tool／flow runtime，這兩項採中性計分，不用來比較速度。
