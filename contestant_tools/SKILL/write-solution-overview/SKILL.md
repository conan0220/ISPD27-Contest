---
name: write-solution-overview
description: 依 contestant_tools/README.md 的 Solution 開發流程，根據實作撰寫或更新單一 ISPD27 solution 的 solution.md。區分方案層級的情境與解法，以及 Greedy stage 內的候選決策；不改程式或跑分。
---

# 撰寫 solution.md

先讀 [README 的 Solution 開發流程](../../README.md#solution-開發流程)。在 `contestant_tools/solutions/<solution_name>/solution.md` 用繁體中文說明這份方案解決的一個或多個電路情境。以實際程式為準，不把 README 的五步開發閉環照抄為演算法流程。

## 寫作前先核對

1. 讀方案入口、`pipeline.json`（如有）、各 stage 的程式與現有 `solution.md`。
2. 先確認方案內有哪些 stage、執行順序及電路如何交接，再看各 stage 實際採用的操作與限制。分清楚哪些是方案的決策，哪些是 evaluator 的檢查。
3. `solution.md` 說明設計及決策規則，不收錄分數、實測結果或改善率；這些留在 `report.md`。

## 固定章節

1. **定義問題情境**：說明要改善的瓶頸、辨識條件與適用範圍。不用特定測資名稱充當判斷規則。有具體電路瓶頸時，用小電路圖標出訊號方向、關鍵 pin 或 net，並說明該量測什麼。若是純對照組，說明比較目的即可。
2. **設計對應解法**：說明各情境對應的操作與實際採用的做法。多 stage 方案先交代 pipeline 順序及交接，再分別說明各 stage。必要時可用 high-level 流程圖；若要讓讀者跳到步驟說明，可用 Markdown 連結，例如 `[挑選候選](#step-1)` 對應 `### Step 1`。

### Greedy stage 的說明

只有實作了 Greedy 候選迴圈，才在對應的 stage 下寫「解法的接受條件」，不將它列為通用章節。交代候選從哪裡來、用哪些指標與門檻判斷、何時套用或回滾，以及停止條件。若有加權公式，寫明比較基準、正規化與權重來源；不要把內部判斷當成正式評分，也不要補寫程式沒有的行為。不是 Greedy 的 stage，直接描述它實際的選擇規則與限制。

### 問題情境的小電路圖

只畫和瓶頸相關的結構。可用 Mermaid 或等寬文字圖；以下為示意，不代表實際測資或量測結果。

```text
情境 A：輸入邊緣慢、輸出負載小
[U0] ──慢邊緣──> A [U1] Y ──輕載──> [U2]

情境 B：同一條 net 在多條 setup 違規路徑上
                      ┌──> [FF1/D：setup slack < 0]
[U0/Y] ──共用 net─────┤
                      └──> [FF2/D：setup slack < 0]
```

A 看 U1/A 的 input slew 和 U1/Y 的 output load；B 看同一 net 是否出現在多個違規 endpoint 的路徑上。只選與實作相符的情境。

## 輸出格式

```markdown
# <Solution 名稱>

## 定義問題情境
<瓶頸、可量測的辨識條件，以及適用的小電路圖>

## 設計對應解法
<情境對應的操作、stage 與 pipeline 順序>

### <Greedy stage 名稱（有才寫）>
<候選產生、解法的接受條件、套用或回滾、停止條件>
```

交付前確認兩個層次沒有混在一起，流程連結有對應標題，文件不含正式評測結果。只修改指定的 `solution.md`，不改程式、不重跑評測。
