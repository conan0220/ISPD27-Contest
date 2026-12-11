# Official Resizer

目的：保存主辦方的 OpenROAD Resizer 成績，讓每個研究方案有同一個比較對象。

```text
官方 post-CTS DEF / Verilog
  → OpenROAD Resizer 修復電氣規則與 setup / hold，保護 clock tree
  → 合法化、global routing、寄生估算與 MCMM 評測
  → 官方 resizer.csv ＋ runtimes.json
  → 套用暫定評分設定，產生六案對照報表
```

依官方 evaluator 說明，Nyuzi 與 CoralNPU 將 hold buffer 上限設為 100%，其餘四案採 OpenROAD 預設上限。Runtime 採主辦方的 8-thread 量測。這份 solution 只保存官方結果，不是本地重跑，也不是可提交的 solver。
