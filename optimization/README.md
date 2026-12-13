# ISPD27 Solution 使用指南

## Big picture

用 `ispd27` 建立優化方案、決定執行順序，再評測輸出電路。

```text
輸入電路 → [ Solution：優化 ] → 最終 DEF／Verilog → [ Evaluator：評分 ] → report.md
                   │
                   └─ Pipeline：Stage 1 → Stage 2 → … → Stage N
```

各 stage 接手上一階段改完的電路，中間不輸出檔案，整條 pipeline 跑完才輸出一次。

```text
optimization/
├── README.md          # ispd27 使用指南
├── STAGE_API.md       # 共用函式參考
├── SKILL/             # 方案文件撰寫指南
├── scripts/           # 建立、執行與評測方案
├── solutions/         # 只放各個優化方案
│   └── <solution_name>/
└── best/              # 最佳方案與報表索引
```

| 名詞 | 意思 |
| --- | --- |
| `optimization/solutions/` | 存放各個優化方案的目錄。 |
| `solution` | 解決一個或多個優化情境、可獨立評測的方案。可以包含一個或多個 stage。 |
| `stage` | 一個優化步驟，例如把關鍵路徑上的合格 cell 換成 SLVT。開發時可使用 [Stage API](STAGE_API.md)。 |
| `pipeline` | 同一個 solution 內按順序執行的 stages。下一步直接接手上一步改完的電路，最後才輸出。 |

## 開發一個 solution

1. **定義問題情境**：用可量測的條件描述瓶頸。例如用小電路圖標出上游 driver、input slew 偏慢的 pin，以及輕載的輸出 net。用電路特徵定義情境，不把特定測資名稱當判斷條件。
2. **設計對應解法**：依瓶頸提出候選操作。例如上述情境先試改善上游 driver，而不是直接放大目前的 cell。一個 solution 可以搭配多種情境與解法。
3. **驗證並決定是否保留**：試做後，用 MCMM 時序、功耗等指標估算淨分數，並確認改動合法。合法且預估淨分數改善才保留，否則回滾。

情境決定試什麼，接受準則決定試完留不留。

### 產生或更新 solution.md

將下方 prompt 貼給可讀取這個 repo 的 AI 工具，並把 `<solution_name>` 換成實際的方案名稱。格式詳見 [solution.md 寫作 Skill](SKILL/write-solution-overview/SKILL.md)。

```text
請先讀 optimization/SKILL/write-solution-overview/SKILL.md，
再檢查 optimization/solutions/<solution_name>/ 的實作。
依實際行為，以繁體中文建立或更新該方案的 solution.md，
依序寫「定義問題情境」「設計對應解法」「驗證並決定是否保留」。
在「定義問題情境」用小電路示意圖輔助說明。評測結果只留在 report.md。
只修改該份 solution.md，不改程式也不重跑評測。
```

## 啟用指令

在 repo 根目錄執行一次，把 `ispd27` 加到目前 terminal 的 PATH：

```bash
export PATH="$PWD/bin:$PATH"
```

指令中的 `<...>` 是要替換的值。輸入時請使用實際名稱、案例或時間戳，不要保留角括號。`[...]` 表示可省略，`...` 表示還可以再填更多值。

## 建立與管理 solution

```text
ispd27 solution create <solution_name>
ispd27 solution list
ispd27 solution show <solution_name>
```

新方案的第一個優化階段寫在 `optimization/solutions/<solution_name>/stages/001.tcl`，演算法概覽寫在同一個方案的 `solution.md`。

### 組合多個 solution

```text
ispd27 solution create <solution_name> --stages <solution_1> <solution_2> ...
ispd27 solution show <solution_name>
```

`--stages` 由左到右執行。上例先跑 `<solution_1>`，再讓 `<solution_2>` 繼續優化同一份電路，最後才輸出 DEF／Verilog。建立時會固定各階段的程式版本；日後修改來源方案不會影響已建立的組合。只有支援 stage 的方案可以組合。

## 評測 solution

Pipeline 開發完成後，再用 `ispd27 eval` 對整個 solution 跑正式評測，查看最終分數與各項指標。

```text
# 評測全部六案
ispd27 eval <solution_name>

# 只評測指定案例
ispd27 eval <solution_name> -c <case_name> [<case_name> ...]

# 使用 GPU
ispd27 eval <solution_name> -c <case_name> --gpu
```

- `-c <case_name> [<case_name> ...]`：指定案例。可用 `aes`、`aes/scan`、`jpeg`、`jpeg/scan`、`nyuzi`、`coralnpu`。
- `--gpu`：讓評測中的 solution 可使用 GPU，預設不啟用。
- `--no-keep-out-dir`：不保留各案完整輸出；仍保留分數與報表。

### 從既有結果接續優化

```text
ispd27 eval <solution_name> --from-solution <source_solution_name> --from-run <run_timestamp> [-c <case_name>]
```

`--from-solution` 與 `--from-run` 必須一起給，後者只填時間戳。省略 `-c` 時會接續來源 run 的所有案例；若指定 `-c`，一次只選一案。來源 run 必須保留通過驗證的輸出。接續評測供實驗比較，不計入 `best`。

## 查看結果

評測結果放在 `optimization/solutions/<solution_name>/runs/<run_timestamp>/`。先開 `report.md` 看分數和各案明細；只跑部分案例時顯示小計。[best/run/report.md](best/run/report.md) 顯示目前最高分的完整六案結果。
