# Baseline

目的：用主辦方未做最佳化的 post-CTS 設計，當作衡量各方案改善幅度的起點。

```text
官方 post-CTS DEF / Verilog（不修改）
  → 官方評測：global routing、寄生估算、MCMM 時序與功耗
  → 官方 baseline.csv
  → 套用暫定評分設定，產生六案對照報表
```

此 solution 只保存官方參考結果，不是可提交的 solver。Baseline 沒有正式的 tool / flow runtime，計分採中性處理。六案總分是每案權重 1 的內部比較值。
