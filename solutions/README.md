# Solution 跑分指南

## 1. 建立 solution

在 lab server 的 repo 根目錄執行：

```bash
solutions/scripts/create_solution.sh -s my_solution
```

把 `my_solution` 換成你的 solution 名稱，然後在 `solutions/my_solution/run.sh` 實作或呼叫自己的演算法。每個 solution 是一個資料夾；solver 是裡面負責優化的程式。Solver 接收測資目錄、平台目錄、輸出目錄及 top module，並輸出優化後的 DEF 和 Verilog。若未修改新建的 `run.sh`，電路不會被優化，無法取得正式評測分數。

## 2. 執行評測

```bash
# 跑全部六個案例
solutions/scripts/eval_solution.sh -s my_solution

# 只跑指定案例
solutions/scripts/eval_solution.sh -s my_solution -c aes aes/scan jpeg

# 只跑 AES，並保留完整評測輸出
solutions/scripts/eval_solution.sh -s my_solution -c aes --keep-out-dir
```

- `-s <solution_name>`：必填，填 `solutions/` 下的 solution 資料夾名稱。
- `-c <case> ...`：選填，只跑列出的案例。可用名稱：`aes`、`aes/scan`、`jpeg`、`jpeg/scan`、`nyuzi`、`coralnpu`。
- `--keep-out-dir`：選填，保留每個案例的完整評測輸出。

## 3. 查看結果

每次跑分會建立 `solutions/<solution_name>/runs/<時間戳>/`。時間戳用台灣時間，精確到秒，例如 `20261210T232430`。

- `report.md`：先看這份報表。只跑部分案例時，顯示的是小計，不是六案總分。
- `data/<case>_score.json`：各案例的分數明細。
- `data/<case>_summary.csv`：評測器輸出的原始 metrics。
- `<case>/`：只有帶 `--keep-out-dir` 才會保留，例如 `aes/`、`aes_scan/`。

有案例失敗時，終端會顯示錯誤，報表仍會列出已取得的分數。