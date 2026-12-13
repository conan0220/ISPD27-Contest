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
contestant_tools/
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
| `contestant_tools/solutions/` | 存放各個優化方案的目錄。 |
| `solution` | 解決一個或多個優化情境、可獨立評測的方案。可以包含一個或多個 stage。 |
| `stage` | 一個優化步驟，例如把關鍵路徑上的合格 cell 換成 SLVT。開發時可使用 [Stage API](STAGE_API.md)。 |
| `pipeline` | 同一個 solution 內按順序執行的 stages。下一步直接接手上一步改完的電路，最後才輸出。 |

## 開發一個 solution

1. **定義問題情境**：用可量測的條件描述瓶頸。例如用小電路圖標出上游 driver、input slew 偏慢的 pin，以及輕載的輸出 net。用電路特徵定義情境，不把特定測資名稱當判斷條件。
2. **設計對應解法**：依瓶頸提出候選操作。例如上述情境先試改善上游 driver，而不是直接放大目前的 cell。一個 solution 可以搭配多種情境與解法。
3. **解法的接受條件**：根據問題情境的優化目標，定義試做後要量測的指標、比較門檻，以及不可違反的限制。達到接受條件才保留改動；若已套用但不符合，就回滾。不必把正式評測分數當作每次操作的目標。

情境決定試什麼，接受條件決定試完留不留。

### 如何找出問題情境

1. **決定這輪要改善什麼**：從當前電路的 `report.md` 找出主要扣分的 case、mode／corner 與 metric。扣分收斂後，不必只看負分：比較繼續改善 Timing 的收益，以及利用既有 slack 降低 Power 的機會。
2. **找共同的電路特徵**：在同一個 mode／corner 看 STA 或功耗明細。修 Timing 時，比對一批端點的最差路徑，找共用的 cell／net、慢 slew 或重負載；降 Power 時，從高 leakage 的 cell 找候選，並確認它是否也在 setup／hold 的關鍵路徑上。
3. **用小實驗驗證成因**：只改一顆 cell、一條 net 或一小組候選，重算目標指標與時序、功耗等限制。確認是這個改動帶來收益，而不只是看到兩個特徵同時出現。
4. **整理成可重用的規則**：把確認的情境寫成可量測的辨識條件，不綁定特定測資或元件名稱。保留改動後，回到第 1 步，用更新後的電路重排優先順序。

### 範例：共用 cell 的 Vt swap

以下是虛構的小電路與示意數字，不是評測結果。

**1. 定義問題情境**

```text
                               ┌──> [FF1/D：setup slack −90 ps]
[FF0/Q] ──> [U1：一般 Vt] ─────┤
                               └──> [FF2/D：setup slack −60 ps]
```

在這個示意 scenario 中，兩個違規端點的最差 setup 路徑都經過同一顆組合邏輯 cell U1，且是唯二的 setup 違規端點，因此 Setup TNS 為 −150 ps。目標是利用共用的 U1 同時改善兩條路徑，但不要付出過多的 Leakage Power。

**2. 設計對應解法**

只試把 U1 換成同功能、同 footprint 的低 Vt 版本，不改連線或 clock tree。換完重新量測兩個端點的 setup slack、電路的 leakage，並檢查各 mode／corner 的 hold，因為資料變快也可能造成 hold 違規。

**3. 解法的接受條件**

示意：換完 FF1/D 變成 −60 ps，FF2/D 變成 −30 ps，Setup TNS 從 −150 ps 改善到 −90 ps。若電路總 leakage 從 10 µW 升到 11 µW，以改動前的數值正規化：

- TNS 改善比例：`(150 − 90) / 150 = 40%`。
- Leakage 增加比例：`(11 − 10) / 10 = 10%`。
- 若示意權重為 0.7 和 0.3，淨收益為 `0.7 × 0.40 − 0.3 × 0.10 = +0.25`。

本例只有在**淨收益大於零、各 mode／corner 的 hold slack 都不低於 0，且改動合法**時才保留；即使淨收益為正，新增 hold 違規也會回滾。權重可依目標設定或參考比賽方公布的權重；這裡的 +0.25 只是內部判斷值。

### 產生或更新 solution.md

將下方 prompt 貼給可讀取這個 repo 的 AI 工具，並把 `<solution_name>` 換成實際的方案名稱。格式詳見 [solution.md 寫作 Skill](SKILL/write-solution-overview/SKILL.md)。

```text
請先讀 contestant_tools/SKILL/write-solution-overview/SKILL.md，
再檢查 contestant_tools/solutions/<solution_name>/ 的實作。
依實際行為，以繁體中文建立或更新該方案的 solution.md，
依序寫「定義問題情境」「設計對應解法」「解法的接受條件」，說明實際目標、判斷指標與限制，不預設以競賽分數為目標。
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

新方案的第一個優化階段寫在 `contestant_tools/solutions/<solution_name>/stages/001.tcl`，演算法概覽寫在同一個方案的 `solution.md`。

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

評測結果放在 `contestant_tools/solutions/<solution_name>/runs/<run_timestamp>/`。先開 `report.md` 看分數和各案明細；只跑部分案例時顯示小計。[best/run/report.md](best/run/report.md) 顯示目前最高分的完整六案結果。
