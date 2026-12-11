# Baseline 官方參考成績

Run: 20261211T133252

來源：主辦方提供的參考 CSV 與暫定評分設定。僅供比較，沒有重新評測或核發提交認證。

未提供 baseline 的 tool/flow runtime；Runtime 計分設為中性，明細不列假設值。

**六案總分: -641.033859** (6/6)

內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。

**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。

全案項目包含 Runtime、Displacement 和 Overflow。

**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。

## 總覽

總分＝各 case 分數加總（每案權重 1）。

| Case | 分數 | 影響占比 | 最大扣分項 | 主要扣分 scenario | 狀態 |
| --- | --- | --- | --- | --- | --- |
| [coralnpu](#coralnpu) | <span style="color:#c62828">-373.520790</span> | 58.3% | **[Hold <span style="color:#c62828">-373.570789</span>](#coralnpu-hold)** | BC | PASS |
| [nyuzi](#nyuzi) | <span style="color:#c62828">-247.657608</span> | 38.6% | **[Hold <span style="color:#c62828">-247.707606</span>](#nyuzi-hold)** | BC | PASS |
| [jpeg-scan](#jpeg-scan) | <span style="color:#c62828">-12.917654</span> | 2.0% | **[Hold <span style="color:#c62828">-12.967652</span>](#jpeg-scan-hold)** | BC_test | PASS |
| [aes-scan](#aes-scan) | <span style="color:#c62828">-5.230996</span> | 0.8% | **[Hold <span style="color:#c62828">-5.280993</span>](#aes-scan-hold)** | BC_test | PASS |
| [jpeg](#jpeg) | <span style="color:#c62828">-1.344646</span> | 0.2% | **[Hold <span style="color:#c62828">-1.394638</span>](#jpeg-hold)** | BC | PASS |
| [aes](#aes) | <span style="color:#c62828">-0.362165</span> | 0.1% | **[Hold <span style="color:#c62828">-0.412158</span>](#aes-hold)** | BC | PASS |

## coralnpu

**Case 分數：-373.520790**

MCMM 扣了 **373.570789 分**，全案項目 加了 **0.049999 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#coralnpu-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#coralnpu-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#coralnpu-hold) | **<span style="color:#c62828">-373.570789</span>** | 100.0% | BC |
| [ERC](#coralnpu-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#coralnpu-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#coralnpu-displacement) | <span style="color:#08783f">+0.049999</span> | 0.0% | - |
| [Overflow](#coralnpu-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### coralnpu MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-271.843541</span> | 72.8% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-101.645484</span> | 27.2% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-0.081763</span> | 0.0% |

### coralnpu Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-271.033506</span> (72.6%) | <span style="color:#c62828">-0.810036</span> (0.2%) | <span style="color:#c62828">-271.843541</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-101.144697</span> (27.1%) | <span style="color:#c62828">-0.500786</span> (0.1%) | <span style="color:#c62828">-101.645484</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.081763</span> (0.0%) | <span style="color:#c62828">-0.081763</span> |

### coralnpu ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### coralnpu Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049999</span> |

### coralnpu Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### coralnpu 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -1244 ps | -1244 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -1.11606e+07 ps | -1.11606e+07 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-34.3035 ps</span> | -34.3035 ps | +0 ps | +0.0% | -24.3035 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-814101 ps</span> | -814101 ps | +0 ps | +0.0% | -813101 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 1195 mW | 1195 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 2.9 mW | 2.9 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 67566.9 ps | 67566.9 ps | +0 ps | -0.0% | — |
| BC | Capacitance violations | Baseline | 240.033 fF | 240.033 fF | +0 fF | -0.0% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -1691.29 ps | -1691.29 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -1.26286e+07 ps | -1.26286e+07 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | <span style="color:#c62828">-25.0251 ps</span> | -25.0251 ps | +0 ps | +0.0% | -15.0251 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | <span style="color:#c62828">-304434 ps</span> | -304434 ps | +0 ps | +0.0% | -303434 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 897 mW | 897 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 4.43 mW | 4.43 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 97914.2 ps | 97914.2 ps | +0 ps | -0.0% | — |
| TC | Capacitance violations | Baseline | 208.505 fF | 208.505 fF | +0 fF | -0.0% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -2562.89 ps | -2562.89 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -1.51331e+07 ps | -1.51331e+07 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | <span style="color:#c62828">-12.4531 ps</span> | -12.4531 ps | +0 ps | +0.0% | -2.45315 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -452.07 ps | -452.07 ps | +0 ps | +0.0% | +547.93 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 745 mW | 745 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 27.5 mW | 27.5 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 1.04168e+06 ps | 1.04168e+06 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 202.98 fF | 202.98 fF | +0 fF | -0.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0416606 µm | -0.0416606 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |

## nyuzi

**Case 分數：-247.657608**

MCMM 扣了 **247.707606 分**，全案項目 加了 **0.049998 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#nyuzi-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#nyuzi-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#nyuzi-hold) | **<span style="color:#c62828">-247.707606</span>** | 100.0% | BC |
| [ERC](#nyuzi-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#nyuzi-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#nyuzi-displacement) | <span style="color:#08783f">+0.049998</span> | 0.0% | - |
| [Overflow](#nyuzi-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### nyuzi MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-149.021446</span> | 60.2% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-82.525501</span> | 33.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-16.160659</span> | 6.5% |

### nyuzi Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### nyuzi Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### nyuzi Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-147.719031</span> (59.6%) | <span style="color:#c62828">-1.302415</span> (0.5%) | <span style="color:#c62828">-149.021446</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-81.354823</span> (32.8%) | <span style="color:#c62828">-1.170678</span> (0.5%) | <span style="color:#c62828">-82.525501</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-15.351200</span> (6.2%) | <span style="color:#c62828">-0.809459</span> (0.3%) | <span style="color:#c62828">-16.160659</span> |

### nyuzi ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### nyuzi Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### nyuzi Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049998</span> |

### nyuzi Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### nyuzi 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -546.189 ps | -546.189 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -1.79918e+06 ps | -1.79918e+06 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-49.0764 ps</span> | -49.0764 ps | +0 ps | +0.0% | -39.0764 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-444158 ps</span> | -444158 ps | +0 ps | +0.0% | -443158 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 745.6 mW | 745.6 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 7.97 mW | 7.97 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 791.74 ps | 791.74 ps | +0 ps | -0.0% | — |
| BC | Capacitance violations | Baseline | 2.73091 fF | 2.73091 fF | +0 fF | -0.0% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -818.545 ps | -818.545 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -2.59635e+06 ps | -2.59635e+06 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | <span style="color:#c62828">-45.1238 ps</span> | -45.1238 ps | +0 ps | +0.0% | -35.1238 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | <span style="color:#c62828">-245065 ps</span> | -245065 ps | +0 ps | +0.0% | -244065 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 670.9 mW | 670.9 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 8.45 mW | 8.45 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 3210.19 ps | 3210.19 ps | +0 ps | -0.0% | — |
| TC | Capacitance violations | Baseline | 6.97963 fF | 6.97963 fF | +0 fF | -0.0% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -1291.39 ps | -1291.39 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -4.22838e+06 ps | -4.22838e+06 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | <span style="color:#c62828">-34.2862 ps</span> | -34.2862 ps | +0 ps | +0.0% | -24.2862 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | <span style="color:#c62828">-47053.6 ps</span> | -47053.6 ps | +0 ps | +0.0% | -46053.6 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 655.6 mW | 655.6 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 15.7 mW | 15.7 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 496676 ps | 496676 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 47.9769 fF | 47.9769 fF | +0 fF | -0.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0242577 µm | -0.0242577 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |

## jpeg-scan

**Case 分數：-12.917654**

MCMM 扣了 **12.967652 分**，全案項目 加了 **0.049998 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-scan-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#jpeg-scan-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#jpeg-scan-hold) | **<span style="color:#c62828">-12.967652</span>** | 99.6% | BC_test |
| [ERC](#jpeg-scan-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#jpeg-scan-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#jpeg-scan-displacement) | <span style="color:#08783f">+0.049998</span> | 0.4% | - |
| [Overflow](#jpeg-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-8.796631</span> | 67.8% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-4.112710</span> | 31.7% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-0.058312</span> | 0.4% |

### jpeg-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.166667 | <span style="color:#c62828">-8.489607</span> (65.5%) | <span style="color:#c62828">-0.307024</span> (2.4%) | <span style="color:#c62828">-8.796631</span> |
| TC_test | scan test | 0.166667 | <span style="color:#c62828">-3.892969</span> (30.0%) | <span style="color:#c62828">-0.219741</span> (1.7%) | <span style="color:#c62828">-4.112710</span> |
| WC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.058312</span> (0.4%) | <span style="color:#c62828">-0.058312</span> |

### jpeg-scan ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049998</span> |

### jpeg-scan Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -350.714 ps | -350.714 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -197937 ps | -197937 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | -1.53862 ps | -1.53862 ps | +0 ps | +0.0% | +8.46138 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -11.6121 ps | -11.6121 ps | +0 ps | +0.0% | +988.388 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 308 mW | 308 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 0.0985 mW | 0.0985 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| TC | Setup WNS | Baseline | -489.484 ps | -489.484 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -277074 ps | -277074 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 231 mW | 231 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 0.153 mW | 0.153 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| WC | Setup WNS | Baseline | -757.087 ps | -757.087 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -456033 ps | -456033 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 191.7 mW | 191.7 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 0.978 mW | 0.978 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 2186.71 ps | 2186.71 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | <span style="color:#c62828">-28.4233 ps</span> | -28.4233 ps | +0 ps | +0.0% | -18.4233 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | <span style="color:#c62828">-51937.7 ps</span> | -51937.7 ps | +0 ps | +0.0% | -50937.7 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | <span style="color:#c62828">-23.1858 ps</span> | -23.1858 ps | +0 ps | +0.0% | -13.1858 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | <span style="color:#c62828">-24357.8 ps</span> | -24357.8 ps | +0 ps | +0.0% | -23357.8 ps（門檻 -1000 ps） |
| TC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| WC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Hold WNS | Baseline | <span style="color:#c62828">-13.499 ps</span> | -13.499 ps | +0 ps | +0.0% | -3.49905 ps（門檻 -10 ps） |
| WC_test | Hold TNS | Baseline | -874.924 ps | -874.924 ps | +0 ps | +0.0% | +125.076 ps（門檻 -1000 ps） |
| WC_test | Slew violations | Baseline | 2186.71 ps | 2186.71 ps | +0 ps | -0.0% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0299751 µm | -0.0299751 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |

## aes-scan

**Case 分數：-5.230996**

MCMM 扣了 **5.280993 分**，全案項目 加了 **0.049997 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-scan-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#aes-scan-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#aes-scan-hold) | **<span style="color:#c62828">-5.280993</span>** | 99.1% | BC_test |
| [ERC](#aes-scan-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#aes-scan-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#aes-scan-displacement) | <span style="color:#08783f">+0.049997</span> | 0.9% | - |
| [Overflow](#aes-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-2.758334</span> | 52.2% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-1.828239</span> | 34.6% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-0.694420</span> | 13.1% |

### aes-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### aes-scan Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### aes-scan Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.166667 | <span style="color:#c62828">-2.219645</span> (42.0%) | <span style="color:#c62828">-0.538689</span> (10.2%) | <span style="color:#c62828">-2.758334</span> |
| TC_test | scan test | 0.166667 | <span style="color:#c62828">-1.373774</span> (26.0%) | <span style="color:#c62828">-0.454465</span> (8.6%) | <span style="color:#c62828">-1.828239</span> |
| WC_test | scan test | 0.166667 | <span style="color:#c62828">-0.398561</span> (7.5%) | <span style="color:#c62828">-0.295859</span> (5.6%) | <span style="color:#c62828">-0.694420</span> |

### aes-scan ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### aes-scan Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### aes-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049997</span> |

### aes-scan Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### aes-scan 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -209.689 ps | -209.689 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -36148.8 ps | -36148.8 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | -9.5544 ps | -9.5544 ps | +0 ps | +0.0% | +0.445601 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -321.092 ps | -321.092 ps | +0 ps | +0.0% | +678.908 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 284 mW | 284 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 0.0257 mW | 0.0257 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -312.61 ps | -312.61 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -49875.2 ps | -49875.2 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 211.3 mW | 211.3 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 0.04 mW | 0.04 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -494.211 ps | -494.211 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -72692.9 ps | -72692.9 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 176 mW | 176 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 0.252 mW | 0.252 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 1454.27 ps | 1454.27 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | <span style="color:#c62828">-42.3246 ps</span> | -42.3246 ps | +0 ps | +0.0% | -32.3246 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | <span style="color:#c62828">-14317.9 ps</span> | -14317.9 ps | +0 ps | +0.0% | -13317.9 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | <span style="color:#c62828">-37.2706 ps</span> | -37.2706 ps | +0 ps | +0.0% | -27.2706 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | <span style="color:#c62828">-9242.65 ps</span> | -9242.65 ps | +0 ps | +0.0% | -8242.65 ps（門檻 -1000 ps） |
| TC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Hold WNS | Baseline | <span style="color:#c62828">-27.7533 ps</span> | -27.7533 ps | +0 ps | +0.0% | -17.7533 ps（門檻 -10 ps） |
| WC_test | Hold TNS | Baseline | <span style="color:#c62828">-3391.37 ps</span> | -3391.37 ps | +0 ps | +0.0% | -2391.37 ps（門檻 -1000 ps） |
| WC_test | Slew violations | Baseline | 1454.27 ps | 1454.27 ps | +0 ps | -0.0% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0159378 µm | -0.0159378 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |

## jpeg

**Case 分數：-1.344646**

MCMM 扣了 **1.394638 分**，全案項目 加了 **0.049992 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#jpeg-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#jpeg-hold) | **<span style="color:#c62828">-1.394638</span>** | 96.5% | BC |
| [ERC](#jpeg-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#jpeg-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#jpeg-displacement) | <span style="color:#08783f">+0.049992</span> | 3.5% | - |
| [Overflow](#jpeg-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-1.394638</span> | 100.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### jpeg Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### jpeg Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### jpeg Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-1.387466</span> (99.5%) | <span style="color:#c62828">-0.007172</span> (0.5%) | <span style="color:#c62828">-1.394638</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### jpeg ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### jpeg Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### jpeg Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049992</span> |

### jpeg Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### jpeg 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -344.796 ps | -344.796 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -192268 ps | -192268 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-10.2152 ps</span> | -10.2152 ps | +0 ps | +0.0% | -0.21519 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-5162.4 ps</span> | -5162.4 ps | +0 ps | +0.0% | -4162.4 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 208.6 mW | 208.6 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 0.0877 mW | 0.0877 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -483.732 ps | -483.732 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -268377 ps | -268377 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | -4.63563 ps | -4.63563 ps | +0 ps | +0.0% | +5.36437 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -83.8328 ps | -83.8328 ps | +0 ps | +0.0% | +916.167 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 157.9 mW | 157.9 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 0.135 mW | 0.135 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -746.404 ps | -746.404 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -442684 ps | -442684 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 129.8 mW | 129.8 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 0.838 mW | 0.838 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 2157.12 ps | 2157.12 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.00620839 µm | -0.00620839 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |

## aes

**Case 分數：-0.362165**

MCMM 扣了 **0.412158 分**，全案項目 加了 **0.049993 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-setup) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Power](#aes-power) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Hold](#aes-hold) | **<span style="color:#c62828">-0.412158</span>** | 89.2% | BC |
| [ERC](#aes-erc) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Runtime](#aes-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#aes-displacement) | <span style="color:#08783f">+0.049993</span> | 10.8% | - |
| [Overflow](#aes-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-0.412158</span> | 100.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### aes Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### aes Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### aes Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.126582</span> (30.7%) | <span style="color:#c62828">-0.285576</span> (69.3%) | <span style="color:#c62828">-0.412158</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### aes ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### aes Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### aes Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.049993</span> |

### aes Overflow

Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Overflow | <span style="color:#6b7280">+0.000000</span> |

### aes 原始數值比較

差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。

Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。

「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。

| Scenario | Metric | 基準來源 | 實際值 | 比較值 | 差值 | 改善率 | Hold 門檻餘裕 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC | Setup WNS | Baseline | -198.651 ps | -198.651 ps | +0 ps | +0.0% | — |
| BC | Setup TNS | Baseline | -32352 ps | -32352 ps | +0 ps | +0.0% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-18.5681 ps</span> | -18.5681 ps | +0 ps | +0.0% | -8.56813 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-1379.75 ps</span> | -1379.75 ps | +0 ps | +0.0% | -379.746 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | 250 mW | 250 mW | +0 mW | -0.0% | — |
| BC | Leakage Power | Baseline | 0.0243 mW | 0.0243 mW | +0 mW | -0.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -282.913 ps | -282.913 ps | +0 ps | +0.0% | — |
| TC | Setup TNS | Baseline | -44544.6 ps | -44544.6 ps | +0 ps | +0.0% | — |
| TC | Hold WNS | Baseline | -7.73359 ps | -7.73359 ps | +0 ps | +0.0% | +2.26641 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -226.772 ps | -226.772 ps | +0 ps | +0.0% | +773.228 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | 186.1 mW | 186.1 mW | +0 mW | -0.0% | — |
| TC | Leakage Power | Baseline | 0.0377 mW | 0.0377 mW | +0 mW | -0.0% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -444.28 ps | -444.28 ps | +0 ps | +0.0% | — |
| WC | Setup TNS | Baseline | -65486.7 ps | -65486.7 ps | +0 ps | +0.0% | — |
| WC | Hold WNS | Baseline | -3.85519 ps | -3.85519 ps | +0 ps | +0.0% | +6.14481 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -68.113 ps | -68.113 ps | +0 ps | +0.0% | +931.887 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | 155.1 mW | 155.1 mW | +0 mW | -0.0% | — |
| WC | Leakage Power | Baseline | 0.237 mW | 0.237 mW | +0 mW | -0.0% | — |
| WC | Slew violations | Baseline | 1565.05 ps | 1565.05 ps | +0 ps | -0.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.00724798 µm | -0.00724798 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
