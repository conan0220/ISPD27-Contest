# Stage API

這份文件給在 `contestant_tools/solutions/<solution_name>/stages/001.tcl` 寫優化演算法的開發者。終端操作請看 [CLI 使用指南](README.md)。

Stage 開始前，設計與 MCMM 情境已載入。同一 pipeline 的 stages 共用記憶體中的電路；不要自行啟動另一個 OpenROAD 或讀寫 DEF／Verilog。

## 時序查詢

| Tcl 介面 | 參數與回傳 |
| --- | --- |
| `::design::scenes` | 回傳此設計的 MCMM 情境名稱清單，不用假設每案都有 scan。 |
| `::design::timing_paths <scene> <kind> [<options> ...]` | `kind` 填 `setup` 或 `hold`。其餘選項交給 OpenSTA 的 `find_timing_paths`，例如 `-endpoint_path_count 1`。回傳 timing path 物件清單。 |
| `::design::violating_paths <scene> <kind>` | 回傳 Tcl dict：`endpoint_name → {slack path}`。只收 slack 小於 0 的路徑，每個 endpoint 保留查到的最差一條。 |
| `::design::path_cells <path>` | 回傳路徑上的 instance 名稱清單；可能重複。 |
| `::design::timing_changed` | 自行改動拓樸後呼叫，標記時序資料失效。下一次共用時序查詢才更新 placement 寄生參數；用 `swap_vt` 不必另外通知。 |

修改電路後應重新查詢時序，不要沿用修改前的 path 物件。

## Instance 查詢與修改

| Tcl 介面 | 參數與回傳 |
| --- | --- |
| `::design::instances` | 回傳 OpenDB instance 物件清單。物件可傳給下列函式。 |
| `::design::instance_name <inst>` | 回傳規範化的 instance 名稱，可與 `path_cells` 對照。 |
| `::design::master_name <inst>` | 回傳目前的 library cell 名稱。 |
| `::design::protected <inst>` | 未放置、`dont_touch`、macro 或連到 clock 的 instance 會被跳過。回傳 `1` 表示保護、`0` 表示通過這一層篩選。 |
| `::design::swap_vt <inst> <vt>` | `vt` 填 `R`、`L` 或 `SL`。只換等效、同尺寸且 pin 相容的 cell，不移動 instance。回傳 `1` 表示已改動，`0` 表示跳過或已是目標 Vt；無效 Vt 或替換驗證失敗會報錯。 |

## 範例：列出各情境的 setup 違規端點數

```tcl
foreach scene [::design::scenes] {
    set violations [::design::violating_paths $scene setup]
    puts "$scene: [dict size $violations] setup violations"
}
```

目前未提供插 buffer、拆 net、重接 sinks、合法化或自動回滾的共用 API。是否接受或回滾一次改動，由演算法自行決定。
