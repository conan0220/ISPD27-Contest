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

第一次使用，先啟用 `ispd27` 並跑一個既有方案，拿到的 `report.md` 就是後續開發的起點。

## 啟用指令

在 repo 根目錄執行一次，把 `ispd27` 加到目前 terminal 的 PATH：

```bash
export PATH="$PWD/bin:$PATH"
```

指令中的 `<...>` 是要替換的值。輸入時請使用實際名稱、案例或時間戳，不要保留角括號。`[...]` 表示可省略，`...` 表示還可以再填更多值。

第一次使用，可先用 `ispd27 solution list` 找一個既有方案，再[評測一個小案例](#評測-solution)。拿到報表後，回到下方的開發流程找瓶頸。

## Solution 開發流程

從現有電路的評測結果找瓶頸，選一個具體情境來改善，再用新一輪評測決定下一步。

```mermaid
flowchart TD
    A["分析電路優化結果的瓶頸<br/>Hold、Setup、Power 等"]
    B["修改或建立 solution"]
    C["定義具體的 Bottleneck 情境"]
    D["提出解法"]
    E["評測 solution"]
    A --> B --> C --> D --> E
    E -->|"用評測結果找下一個瓶頸"| A
```

### 1. 分析電路瓶頸

先用[當前電路的 `report.md`](#查看結果) 決定這輪要改善的 case、mode／corner 與指標。優先看主要扣分項；扣分收斂後，也比較繼續改善 Timing 的收益，以及利用既有 slack 降低 Power 的機會。

### 2. 修改或建立 solution

選定要改善的指標後，[修改既有方案或建立新方案](#建立與管理-solution)。若想先單獨驗證新做法，可以把它寫成獨立 stage，確認有效後再組入 pipeline。

### 3. 定義具體的 Bottleneck 情境

1. **找共同的電路特徵**：在同一個 mode／corner 看 STA 或功耗明細。修 Timing 時，比對一批端點的最差路徑，找共用的 cell／net、慢 slew 或重負載；降 Power 時，找高 leakage 的 cell，並確認它是否也在 setup／hold 關鍵路徑上。
2. **用小實驗驗證成因**：只改一顆 cell、一條 net 或一小組候選，重算目標指標與限制。例如先改善慢 input slew 的上游 driver，再檢查瓶頸是否真的緩解。
3. **整理成可重用的條件**：用可量測的電路特徵辨識情境，不綁定測資或元件名稱。可用小電路圖標出關鍵 cell、net 與受影響的端點。

### 4. 提出解法

依據具體瓶頸，選擇可行的操作與搜尋方式。例如，用 Greedy 逐步保留有收益的改動，或用其他 Heuristic 根據電路特徵排序、縮小搜尋範圍。兩者可以搭配；一個 solution 也可以包含多種情境與解法。不同做法見下方「解法種類」。

### 5. 評測 solution 並回到瓶頸分析

Pipeline 開發完成後，用 [`ispd27 eval`](#評測-solution) 做正式評測。用新的 `report.md` 比對改動前後，再回到第 1 步，找下一個值得處理的瓶頸。

### 解法種類

#### Greedy Solution

先定義要量測的指標、改善門檻、不可違反的限制，以及停止條件。候選解符合接受條件才套用；若已試做但不符合，就回滾。接受條件由問題情境決定，不必以正式評測分數為目標。

```mermaid
flowchart TD
    A["產生候選解"]
    B{"候選解符合接受條件？"}
    C["Apply 候選解"]
    D{"滿足迴圈停止條件？"}
    E["結束，輸出目前電路"]

    A --> B
    B -->|"是"| C
    C --> D
    B -->|"否：不套用；若已試做則回滾"| D
    D -->|"否：用目前電路產生下一個候選解"| A
    D -->|"是"| E
```

**範例：共用 cell 的 Vt swap**

兩條 setup 違規路徑共用 U1。Greedy 先試把 U1 換成同功能的低 Vt cell，再依這三步決定：

1. **量測收益**：假設 Setup TNS 從 −150 ps 改善到 −90 ps（改善 40%），Leakage 從 10 µW 增至 11 µW（增加 10%）。以示意權重計算，淨收益為 `0.7 × 0.40 − 0.3 × 0.10 = +0.25`。
2. **保留或回滾**：淨收益為正、改動合法且未新增 Hold 違規才保留，否則回滾。
3. **繼續或停止**：以保留下來的電路繼續試候選；一輪沒有改動可保留時停止。

`+0.25` 是示意的內部判斷值，不是正式評測分數。

## 建立與管理 solution

有了問題情境和對應解法，就把它寫成可執行的 stage。可以先建一個單 stage 方案，也可以把已驗證的 stages 按順序組合。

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

先用小案例驗證新 stage；整合完成後，再用 `ispd27 eval` 評測整條 pipeline。只跑部分案例時，分數用於單案或同一組案例的比較，不當作六案總分。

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

評測結束後，到該次 run 的 `report.md` 確認各案狀態、分數及主要瓶頸。

## 查看結果

評測結果放在 `contestant_tools/solutions/<solution_name>/runs/<run_timestamp>/`。先開 `report.md` 看分數和各案明細；只跑部分案例時顯示小計。[best/run/report.md](best/run/report.md) 顯示目前最高分的完整六案結果。

看完報表，可以回到[開發流程](#solution-開發流程)重新分析瓶頸；如果只想在這一版的輸出上做對照實驗，可直接接續該次 run。

### 從既有結果接續優化

用來源 solution 的輸出當成下一個 solution 的輸入，不必重跑前一段流程。

```text
ispd27 eval <solution_name> --from-solution <source_solution_name> --from-run <run_timestamp> [-c <case_name>]
```

`--from-solution` 與 `--from-run` 必須一起給，後者只填時間戳。省略 `-c` 時會接續來源 run 的所有案例；若指定 `-c`，一次只選一案。來源 run 必須保留通過驗證的輸出。接續評測供實驗比較，不計入 `best`。

## 產生或更新 solution.md

確認方案的實作後，用 `solution.md` 留下問題情境與解法，讓其他人知道這版改了什麼；分數與實測結果仍留在 `report.md`。

將下方 prompt 貼給可讀取這個 repo 的 AI 工具，並把 `<solution_name>` 換成實際的方案名稱。格式詳見 [solution.md 寫作 Skill](SKILL/write-solution-overview/SKILL.md)。

```text
請依照 contestant_tools/SKILL/write-solution-overview/SKILL.md，為 <solution_name> 建立或更新 solution.md。
```
