# Solution 跑分指南

## 1. 建立 solution

在 lab server 的 repo 根目錄執行：

```bash
solutions/scripts/create_solution.sh -s my_solution
```

把 `my_solution` 換成你的 solution 名稱，然後在 `solutions/my_solution/run.sh` 實作或呼叫自己的演算法。 同一目錄的 `solution.md` 是演算法概覽的起始文件。每個 solution 是一個資料夾；solver 是裡面負責優化的程式。Solver 接收測資目錄、平台目錄、輸出目錄及 top module，並輸出優化後的 DEF 和 Verilog。若未修改新建的 `run.sh`，電路不會被優化，無法取得正式評測分數。

## 2. 執行評測

```bash
# 跑全部六個案例
solutions/scripts/eval_solution.sh -s my_solution

# 只跑指定案例
solutions/scripts/eval_solution.sh -s my_solution -c aes aes/scan jpeg

# 只跑 AES，不保留完整評測輸出
solutions/scripts/eval_solution.sh -s my_solution -c aes --no-keep-out-dir
```

- `-s <solution_name>`：必填，填 `solutions/` 下的 solution 資料夾名稱。
- `-c <case> ...`：選填，只跑列出的案例。可用名稱：`aes`、`aes/scan`、`jpeg`、`jpeg/scan`、`nyuzi`、`coralnpu`。
- `--no-keep-out-dir`：選填。不保留各案例的完整輸出；分數與報表仍會保留。

### 從既有結果接續優化

```bash
# 只接續 A_solution 的 JPEG-scan
solutions/scripts/eval_solution.sh -s B_solution -c jpeg/scan \
  --from-solution A_solution --from-run 20261211T162935

# 接續 A_solution 這一次跑分的所有案例，不是預設跑六案
solutions/scripts/eval_solution.sh -s B_solution --from-solution A_solution --from-run 20261211T162935
```

- `--from-solution` 和 `--from-run` 必須一起給；`--from-run` 只填時間戳。若用 `-c`，一次選來源 run 中的一案。
- 只執行 B_solution，從 A_solution 已保留且通過驗證的 DEF／Verilog 開始。缺少輸出或檔案驗證不符會報錯，不會改用官方初始電路。
- B_solution 的輸出仍使用官方情境評測，等價性仍對官方原始設計驗證。報表比較 B_solution、A_solution 和官方參考，分列舊 solver 時間、新增優化時間、累計工具時間、本次評測耗時。
- 結果放在 B_solution 的 `runs/<時間戳>/`，附案例與來源資訊。接續跑分是內部實驗，不產正式總分、不更新 `best`。預設保留下次接續所需的 out_dir。

## 3. 查看結果

每次跑分會建立 `solutions/<solution_name>/runs/<時間戳>/`。時間戳用台灣時間，精確到秒，例如 `20261210T232430`。

- `run.json`：記錄這次執行的案例和接續來源（如有）。
- `report.md`：先看這份報表。只跑部分案例時，顯示的是小計，不是六案總分。
- `data/<case>_score.json`：一般評測的分數明細；接續模式另存 `data/<case>_continuation.json` 的時間和來源紀錄。
- `data/<case>_summary.csv`：評測器輸出的原始 metrics。
- `<case>/`：預設保留各案例的完整輸出，例如 `aes/`、`aes_scan/`。加上 `--no-keep-out-dir` 可略過。

有案例失敗時，終端會顯示錯誤，報表仍會列出已取得的分數。

## 4. 查看最高分

- [best/run/report.md](best/run/report.md)：目前分數最高的那一次跑分。
- [best/solution/](best/solution/)：目錄內以該方案的名稱提供連結，例如 `best/solution/resizer_hold_uncapped/`。

每次評測結束都會更新比較。現階段只比較 `baseline`、`official_resizer` 和 `resizer_hold_uncapped`；同一次跑分須有全部六案的有效分數才計入，六案各權重 1。同分保留現任。這是本地比較，不代表可提交競賽。兩份官方參考成績不必重跑。

## 5. 用 LLM 產生 solution.md

讓 LLM 在可讀寫此 repo 的工作區執行。把下方的 `<solution-name>` 換成方案資料夾名稱，再直接貼上。格式規範見 [solution.md 撰寫 Skill](SKILL/write-solver-overview/SKILL.md)。

```text
請先讀取 solutions/SKILL/write-solver-overview/SKILL.md，再閱讀 solutions/<solution-name>/run.sh 和它呼叫的演算法程式。根據實際實作，建立或更新 solutions/<solution-name>/solution.md。請使用繁體中文，依序寫「問題描述」「背景知識補充」「High-level 演算法流程圖」，並讓主要方塊可點到圖下的說明。只修改 solution.md，不改程式或跑分。
```
