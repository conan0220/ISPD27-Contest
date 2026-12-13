# Hold 基準交接

目前已驗證的 Hold 基準是 [hold_mcmm](solution.md)：同一套八階段 pipeline 從原始測資跑六案，全部 PASS，六份原始評分 JSON 的 Hold 扣分皆精確為 0.0，六案總分 +4.001791。

- [六案報表](runs/20261213T195824/report.md)
- [評測設定](runs/20261213T195824/run.json)
- [原始評分 JSON 與指標 CSV](runs/20261213T195824/data/)
- [Pipeline 順序](pipeline.json)
- [框架使用方式](../../README.md)

## 重現

從 repo 根目錄執行：

```sh
export PATH="$PWD/bin:$PATH"
ispd27 eval hold_mcmm -c coralnpu nyuzi aes/scan jpeg/scan aes jpeg
```

此 commit 保留評分與報表，不包含大型 DEF、Verilog 或評測中間檔。這些輸出可在 Lab Server 的既有 run 找到，或用上面的指令重產。

## 下一步：優化 Setup

先從既有報表與時序路徑找出具體問題情境，再建立獨立 stage 小案驗證；不要直接改掉這個已驗證基準。整合版先修 Setup，再修 Hold。升版前，用同一套候選 pipeline 跑原始六案，確認全數 PASS 且每案原始 JSON 的 `components.hold_penalty == 0.0`，六案總分也要超過目前基準。
