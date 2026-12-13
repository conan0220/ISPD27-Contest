# Official Resizer 官方參考成績

Run: 20261211T133252

來源：主辦方提供的參考 CSV 與暫定評分設定。僅供比較，沒有重新評測或核發提交認證。

Runtime 使用主辦方量測的數據，與自身相比不加不扣分。

**六案總分: -5.497820** (6/6)

內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。

**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。

全案項目包含 Runtime、Displacement 和 Overflow。

**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。

## 總覽

總分＝各 case 分數加總（每案權重 1）。

| Case | 分數 | 影響占比 | 最大扣分項 | 主要扣分 scenario | 狀態 |
| --- | --- | --- | --- | --- | --- |
| [nyuzi](#nyuzi) | <span style="color:#c62828">-6.050842</span> | 62.9% | **[Hold <span style="color:#c62828">-6.801017</span>](#nyuzi-hold)** | BC | PASS |
| [coralnpu](#coralnpu) | <span style="color:#c62828">-1.248877</span> | 13.0% | **[Hold <span style="color:#c62828">-1.876744</span>](#coralnpu-hold)** | BC | PASS |
| [aes-scan](#aes-scan) | <span style="color:#c62828">-0.258125</span> | 2.7% | **[Hold <span style="color:#c62828">-0.858372</span>](#aes-scan-hold)** | BC_test | PASS |
| [aes](#aes) | <span style="color:#08783f">+0.591343</span> | 6.1% | **[Power <span style="color:#c62828">-0.057726</span>](#aes-power)** | 扣分分散在多個 scenario | PASS |
| [jpeg-scan](#jpeg-scan) | <span style="color:#08783f">+0.695209</span> | 7.2% | **[Hold <span style="color:#c62828">-0.175414</span>](#jpeg-scan-hold)** | BC_test | PASS |
| [jpeg](#jpeg) | <span style="color:#08783f">+0.773472</span> | 8.0% | **[Power <span style="color:#c62828">-0.014019</span>](#jpeg-power)** | 扣分分散在多個 scenario | PASS |

## nyuzi

**Case 分數：-6.050842**

MCMM 扣了 **6.050842 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#nyuzi-setup) | <span style="color:#08783f">+0.596523</span> | 7.9% | - |
| [Power](#nyuzi-power) | <span style="color:#c62828">-0.001194</span> | 0.0% | 扣分分散在多個 scenario |
| [Hold](#nyuzi-hold) | **<span style="color:#c62828">-6.801017</span>** | 90.0% | BC |
| [ERC](#nyuzi-erc) | <span style="color:#08783f">+0.154847</span> | 2.0% | - |
| [Runtime](#nyuzi-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#nyuzi-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#nyuzi-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### nyuzi MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-6.502347</span> | 93.5% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.152982</span> | 2.2% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.298523</span> | 4.3% |

### nyuzi Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.055857</span> (9.4%) | <span style="color:#08783f">+0.096181</span> (16.1%) | <span style="color:#08783f">+0.152039</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.083949</span> (14.1%) | <span style="color:#08783f">+0.122563</span> (20.5%) | <span style="color:#08783f">+0.206512</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.097379</span> (16.3%) | <span style="color:#08783f">+0.140593</span> (23.6%) | <span style="color:#08783f">+0.237972</span> |

### nyuzi Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000273</span> (22.8%) | <span style="color:#c62828">-0.000063</span> (5.3%) | <span style="color:#c62828">-0.000335</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000236</span> (19.8%) | <span style="color:#c62828">-0.000099</span> (8.3%) | <span style="color:#c62828">-0.000335</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000206</span> (17.2%) | <span style="color:#c62828">-0.000318</span> (26.7%) | <span style="color:#c62828">-0.000524</span> |

### nyuzi Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-6.150473</span> (90.4%) | <span style="color:#c62828">-0.541017</span> (8.0%) | <span style="color:#c62828">-6.691490</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.109527</span> (1.6%) | <span style="color:#c62828">-0.109527</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### nyuzi ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.004106</span> (2.7%) | <span style="color:#08783f">+0.033333</span> (21.5%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.037439</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.022999</span> (14.9%) | <span style="color:#08783f">+0.033333</span> (21.5%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.056332</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.027742</span> (17.9%) | <span style="color:#08783f">+0.033333</span> (21.5%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.061075</span> |

### nyuzi Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### nyuzi Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -388.589 ps | -546.189 ps | +157.599 ps | +28.9% | — |
| BC | Setup TNS | Baseline | -1.49769e+06 ps | -1.79918e+06 ps | +301494 ps | +16.8% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-26.2321 ps</span> | -49.0764 ps | +22.8442 ps | +46.5% | -16.2321 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-19451.4 ps</span> | -444158 ps | +424706 ps | +95.6% | -18451.4 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">757.8 mW</span> | 745.6 mW | +12.2 mW | -1.6% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">8 mW</span> | 7.97 mW | +0.03 mW | -0.4% | — |
| BC | Slew violations | Baseline | 694.217 ps | 791.74 ps | -97.5229 ps | +12.3% | — |
| BC | Capacitance violations | Baseline | 0 fF | 2.73091 fF | -2.73091 fF | +100.0% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -517.574 ps | -818.545 ps | +300.97 ps | +36.8% | — |
| TC | Setup TNS | Baseline | -1.94247e+06 ps | -2.59635e+06 ps | +653879 ps | +25.2% | — |
| TC | Hold WNS | Baseline | <span style="color:#c62828">-13.2862 ps</span> | -45.1238 ps | +31.8377 ps | +70.6% | -3.28615 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -80.7275 ps | -245065 ps | +244984 ps | +100.0% | +919.273 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">680.4 mW</span> | 670.9 mW | +9.5 mW | -1.4% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">8.5 mW</span> | 8.45 mW | +0.05 mW | -0.6% | — |
| TC | Slew violations | Baseline | 995.266 ps | 3210.19 ps | -2214.93 ps | +69.0% | — |
| TC | Capacitance violations | Baseline | 0 fF | 6.97963 fF | -6.97963 fF | +100.0% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -746.707 ps | -1291.39 ps | +544.679 ps | +42.2% | — |
| WC | Setup TNS | Baseline | -2.99311e+06 ps | -4.22838e+06 ps | +1.23527e+06 ps | +29.2% | — |
| WC | Hold WNS | Baseline | 0 ps | -34.2862 ps | +34.2862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -47053.6 ps | +47053.6 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">663.7 mW</span> | 655.6 mW | +8.1 mW | -1.2% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">16 mW</span> | 15.7 mW | +0.3 mW | -1.9% | — |
| WC | Slew violations | Baseline | 83313.7 ps | 496676 ps | -413363 ps | +83.2% | — |
| WC | Capacitance violations | Baseline | 0 fF | 47.9769 fF | -47.9769 fF | +100.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.0242577 µm | 0.0242577 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 2717.59 s | 2717.59 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 6965.89 s | 6965.89 s | +0 s | -0.0% | — |

## coralnpu

**Case 分數：-1.248877**

MCMM 扣了 **1.248877 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#coralnpu-setup) | <span style="color:#08783f">+0.619391</span> | 24.7% | - |
| [Power](#coralnpu-power) | <span style="color:#c62828">-0.001050</span> | 0.0% | 扣分分散在多個 scenario |
| [Hold](#coralnpu-hold) | **<span style="color:#c62828">-1.876744</span>** | 74.9% | BC |
| [ERC](#coralnpu-erc) | <span style="color:#08783f">+0.009526</span> | 0.4% | - |
| [Runtime](#coralnpu-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#coralnpu-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#coralnpu-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### coralnpu MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#c62828">-1.723553</span> | 78.4% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.203570</span> | 9.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.271106</span> | 12.3% |

### coralnpu Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.047386</span> (7.7%) | <span style="color:#08783f">+0.112167</span> (18.1%) | <span style="color:#08783f">+0.159554</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.056216</span> (9.1%) | <span style="color:#08783f">+0.152552</span> (24.6%) | <span style="color:#08783f">+0.208768</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.064824</span> (10.5%) | <span style="color:#08783f">+0.186245</span> (30.1%) | <span style="color:#08783f">+0.251069</span> |

### coralnpu Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000126</span> (12.0%) | <span style="color:#c62828">-0.000230</span> (21.9%) | <span style="color:#c62828">-0.000355</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000130</span> (12.4%) | <span style="color:#c62828">-0.000188</span> (17.9%) | <span style="color:#c62828">-0.000318</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000134</span> (12.8%) | <span style="color:#c62828">-0.000242</span> (23.1%) | <span style="color:#c62828">-0.000377</span> |

### coralnpu Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-1.720180</span> (91.7%) | <span style="color:#c62828">-0.156565</span> (8.3%) | <span style="color:#c62828">-1.876744</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.008791</span> (22.0%) | <span style="color:#08783f">+0.002783</span> (7.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.006008</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.003690</span> (9.2%) | <span style="color:#c62828">-0.001190</span> (3.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.004880</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.021963</span> (55.0%) | <span style="color:#c62828">-0.001550</span> (3.9%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.020414</span> |

### coralnpu Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### coralnpu Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -825.394 ps | -1244 ps | +418.61 ps | +33.7% | — |
| BC | Setup TNS | Baseline | -9.57402e+06 ps | -1.11606e+07 ps | +1.58659e+06 ps | +14.2% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-14.6974 ps</span> | -34.3035 ps | +19.6061 ps | +57.2% | -4.69741 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | <span style="color:#c62828">-6160.54 ps</span> | -814101 ps | +807941 ps | +99.2% | -5160.54 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">1204 mW</span> | 1195 mW | +9 mW | -0.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">2.94 mW</span> | 2.9 mW | +0.04 mW | -1.4% | — |
| BC | Slew violations | Baseline | <span style="color:#c62828">85386.1 ps</span> | 67566.9 ps | +17819.2 ps | -26.4% | — |
| BC | Capacitance violations | Baseline | 219.99 fF | 240.033 fF | -20.0431 fF | +8.4% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -917.263 ps | -1691.29 ps | +774.026 ps | +45.8% | — |
| TC | Setup TNS | Baseline | -1.04988e+07 ps | -1.26286e+07 ps | +2.1298e+06 ps | +16.9% | — |
| TC | Hold WNS | Baseline | -3.33444 ps | -25.0251 ps | +21.6906 ps | +86.7% | +6.66556 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -45.5931 ps | -304434 ps | +304389 ps | +100.0% | +954.407 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">904 mW</span> | 897 mW | +7 mW | -0.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">4.48 mW</span> | 4.43 mW | +0.05 mW | -1.1% | — |
| TC | Slew violations | Baseline | <span style="color:#c62828">108753 ps</span> | 97914.2 ps | +10838.6 ps | -11.1% | — |
| TC | Capacitance violations | Baseline | <span style="color:#c62828">215.947 fF</span> | 208.505 fF | +7.44181 fF | -3.6% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -1130.91 ps | -2562.89 ps | +1431.98 ps | +55.9% | — |
| WC | Setup TNS | Baseline | -1.21902e+07 ps | -1.51331e+07 ps | +2.94297e+06 ps | +19.4% | — |
| WC | Hold WNS | Baseline | 0 ps | -12.4531 ps | +12.4531 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -452.07 ps | +452.07 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">751 mW</span> | 745 mW | +6 mW | -0.8% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">27.9 mW</span> | 27.5 mW | +0.4 mW | -1.5% | — |
| WC | Slew violations | Baseline | 355317 ps | 1.04168e+06 ps | -686362 ps | +65.9% | — |
| WC | Capacitance violations | Baseline | <span style="color:#c62828">212.417 fF</span> | 202.98 fF | +9.43726 fF | -4.6% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.0416606 µm | 0.0416606 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 21830.6 s | 21830.6 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 41314.7 s | 41314.7 s | +0 s | -0.0% | — |

## aes-scan

**Case 分數：-0.258125**

MCMM 扣了 **0.258125 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-scan-setup) | <span style="color:#08783f">+0.622342</span> | 39.7% | - |
| [Power](#aes-scan-power) | <span style="color:#c62828">-0.055428</span> | 3.5% | 扣分分散在多個 scenario |
| [Hold](#aes-scan-hold) | **<span style="color:#c62828">-0.858372</span>** | 54.7% | BC_test |
| [ERC](#aes-scan-erc) | <span style="color:#08783f">+0.033333</span> | 2.1% | - |
| [Runtime](#aes-scan-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#aes-scan-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#aes-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.127815</span> | 8.8% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.195709</span> | 13.4% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.276724</span> | 19.0% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-0.741080</span> | 50.8% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-0.117292</span> | 8.0% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### aes-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.076234</span> (12.2%) | <span style="color:#08783f">+0.070058</span> (11.3%) | <span style="color:#08783f">+0.146292</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.097865</span> (15.7%) | <span style="color:#08783f">+0.116087</span> (18.7%) | <span style="color:#08783f">+0.213952</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.112245</span> (18.0%) | <span style="color:#08783f">+0.149854</span> (24.1%) | <span style="color:#08783f">+0.262098</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.003756</span> (6.8%) | <span style="color:#c62828">-0.014721</span> (26.6%) | <span style="color:#c62828">-0.018477</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.003368</span> (6.1%) | <span style="color:#c62828">-0.014875</span> (26.8%) | <span style="color:#c62828">-0.018243</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.004422</span> (8.0%) | <span style="color:#c62828">-0.014286</span> (25.8%) | <span style="color:#c62828">-0.018708</span> |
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
| BC_test | scan test | 0.166667 | <span style="color:#c62828">-0.442512</span> (51.6%) | <span style="color:#c62828">-0.298568</span> (34.8%) | <span style="color:#c62828">-0.741080</span> |
| TC_test | scan test | 0.166667 | <span style="color:#c62828">-0.001483</span> (0.2%) | <span style="color:#c62828">-0.115809</span> (13.5%) | <span style="color:#c62828">-0.117292</span> |
| WC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### aes-scan ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.033333</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> |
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
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -165.618 ps | -209.689 ps | +44.0707 ps | +21.0% | — |
| BC | Setup TNS | Baseline | -27881.5 ps | -36148.8 ps | +8267.35 ps | +22.9% | — |
| BC | Hold WNS | Baseline | -2.957 ps | -9.5544 ps | +6.5974 ps | +69.1% | +7.043 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -5.02544 ps | -321.092 ps | +316.066 ps | +98.4% | +994.975 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">348 mW</span> | 284 mW | +64 mW | -22.5% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0484 mW</span> | 0.0257 mW | +0.0227 mW | -88.3% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -203.741 ps | -312.61 ps | +108.87 ps | +34.8% | — |
| TC | Setup TNS | Baseline | -35232.1 ps | -49875.2 ps | +14643 ps | +29.4% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">254 mW</span> | 211.3 mW | +42.7 mW | -20.2% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0757 mW</span> | 0.04 mW | +0.0357 mW | -89.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -272.034 ps | -494.211 ps | +222.178 ps | +45.0% | — |
| WC | Setup TNS | Baseline | -48214.7 ps | -72692.9 ps | +24478.2 ps | +33.7% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">222.7 mW</span> | 176 mW | +46.7 mW | -26.5% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.468 mW</span> | 0.252 mW | +0.216 mW | -85.7% | — |
| WC | Slew violations | Baseline | 0 ps | 1454.27 ps | -1454.27 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | <span style="color:#c62828">-27.9159 ps</span> | -42.3246 ps | +14.4087 ps | +34.0% | -17.9159 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | <span style="color:#c62828">-3655.07 ps</span> | -14317.9 ps | +10662.8 ps | +74.5% | -2655.07 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | <span style="color:#c62828">-16.9493 ps</span> | -37.2706 ps | +20.3214 ps | +54.5% | -6.94926 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | <span style="color:#c62828">-1008.9 ps</span> | -9242.65 ps | +8233.76 ps | +89.1% | -8.89542 ps（門檻 -1000 ps） |
| TC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Hold WNS | Baseline | 0 ps | -27.7533 ps | +27.7533 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC_test | Hold TNS | Baseline | 0 ps | -3391.37 ps | +3391.37 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC_test | Slew violations | Baseline | 0 ps | 1454.27 ps | -1454.27 ps | +100.0% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.0159378 µm | 0.0159378 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 151.278 s | 151.278 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 327.113 s | 327.113 s | +0 s | -0.0% | — |

## aes

**Case 分數：+0.591343**

MCMM 加了 **0.591343 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-setup) | <span style="color:#08783f">+0.615736</span> | 87.1% | - |
| [Power](#aes-power) | **<span style="color:#c62828">-0.057726</span>** | 8.2% | 扣分分散在多個 scenario |
| [Hold](#aes-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-erc) | <span style="color:#08783f">+0.033333</span> | 4.7% | - |
| [Runtime](#aes-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#aes-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#aes-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.129852</span> | 22.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.192104</span> | 32.5% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.269387</span> | 45.6% |

### aes Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.080322</span> (13.0%) | <span style="color:#08783f">+0.068831</span> (11.2%) | <span style="color:#08783f">+0.149153</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.103484</span> (16.8%) | <span style="color:#08783f">+0.107708</span> (17.5%) | <span style="color:#08783f">+0.211192</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.118243</span> (19.2%) | <span style="color:#08783f">+0.137147</span> (22.3%) | <span style="color:#08783f">+0.255391</span> |

### aes Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.003800</span> (6.6%) | <span style="color:#c62828">-0.015501</span> (26.9%) | <span style="color:#c62828">-0.019301</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.003394</span> (5.9%) | <span style="color:#c62828">-0.015694</span> (27.2%) | <span style="color:#c62828">-0.019088</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.004288</span> (7.4%) | <span style="color:#c62828">-0.015049</span> (26.1%) | <span style="color:#c62828">-0.019337</span> |

### aes Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### aes ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.033333</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> |

### aes Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### aes Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -157.631 ps | -198.651 ps | +41.0198 ps | +20.6% | — |
| BC | Setup TNS | Baseline | -24556.2 ps | -32352 ps | +7795.72 ps | +24.1% | — |
| BC | Hold WNS | Baseline | -0.774741 ps | -18.5681 ps | +17.7934 ps | +95.8% | +9.22526 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -2.78609 ps | -1379.75 ps | +1376.96 ps | +99.8% | +997.214 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">307 mW</span> | 250 mW | +57 mW | -22.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0469 mW</span> | 0.0243 mW | +0.0226 mW | -93.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -191.497 ps | -282.913 ps | +91.4157 ps | +32.3% | — |
| TC | Setup TNS | Baseline | -30715.7 ps | -44544.6 ps | +13829 ps | +31.0% | — |
| TC | Hold WNS | Baseline | -5.0452 ps | -7.73359 ps | +2.68839 ps | +34.8% | +4.9548 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -200.604 ps | -226.772 ps | +26.1679 ps | +11.5% | +799.396 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">224 mW</span> | 186.1 mW | +37.9 mW | -20.4% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0732 mW</span> | 0.0377 mW | +0.0355 mW | -94.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -261.485 ps | -444.28 ps | +182.795 ps | +41.1% | — |
| WC | Setup TNS | Baseline | -42256.6 ps | -65486.7 ps | +23230.1 ps | +35.5% | — |
| WC | Hold WNS | Baseline | -3.85364 ps | -3.85519 ps | +0.00155431 ps | +0.0% | +6.14636 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -65.9342 ps | -68.113 ps | +2.17878 ps | +3.2% | +934.066 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">195 mW</span> | 155.1 mW | +39.9 mW | -25.7% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.451 mW</span> | 0.237 mW | +0.214 mW | -90.3% | — |
| WC | Slew violations | Baseline | 0 ps | 1565.05 ps | -1565.05 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.00724798 µm | 0.00724798 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 83.357 s | 83.357 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 255.523 s | 255.523 s | +0 s | -0.0% | — |

## jpeg-scan

**Case 分數：+0.695209**

MCMM 加了 **0.695209 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-scan-setup) | <span style="color:#08783f">+0.752047</span> | 69.9% | - |
| [Power](#jpeg-scan-power) | <span style="color:#c62828">-0.014756</span> | 1.4% | 扣分分散在多個 scenario |
| [Hold](#jpeg-scan-hold) | **<span style="color:#c62828">-0.175414</span>** | 16.3% | BC_test |
| [ERC](#jpeg-scan-erc) | <span style="color:#08783f">+0.133333</span> | 12.4% | - |
| [Runtime](#jpeg-scan-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#jpeg-scan-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#jpeg-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.267189</span> | 25.5% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.288618</span> | 27.6% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.314817</span> | 30.1% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#c62828">-0.175414</span> | 16.8% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### jpeg-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.108756</span> (14.5%) | <span style="color:#08783f">+0.129859</span> (17.3%) | <span style="color:#08783f">+0.238616</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.120598</span> (16.0%) | <span style="color:#08783f">+0.139506</span> (18.6%) | <span style="color:#08783f">+0.260104</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.118525</span> (15.8%) | <span style="color:#08783f">+0.134801</span> (17.9%) | <span style="color:#08783f">+0.253326</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.001461</span> (9.9%) | <span style="color:#c62828">-0.003299</span> (22.4%) | <span style="color:#c62828">-0.004761</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.001443</span> (9.8%) | <span style="color:#c62828">-0.003377</span> (22.9%) | <span style="color:#c62828">-0.004820</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.001904</span> (12.9%) | <span style="color:#c62828">-0.003272</span> (22.2%) | <span style="color:#c62828">-0.005176</span> |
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
| BC_test | scan test | 0.166667 | <span style="color:#c62828">-0.133271</span> (76.0%) | <span style="color:#c62828">-0.042143</span> (24.0%) | <span style="color:#c62828">-0.175414</span> |
| TC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> (25.0%) | <span style="color:#08783f">+0.033333</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> (25.0%) | <span style="color:#08783f">+0.033333</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.033333</span> (25.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> (25.0%) | <span style="color:#08783f">+0.066667</span> |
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
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -214.084 ps | -350.714 ps | +136.63 ps | +39.0% | — |
| BC | Setup TNS | Baseline | -133356 ps | -197937 ps | +64580.8 ps | +32.6% | — |
| BC | Hold WNS | Baseline | 0 ps | -1.53862 ps | +1.53862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | 0 ps | -11.6121 ps | +11.6121 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">335 mW</span> | 308 mW | +27 mW | -8.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.118 mW</span> | 0.0985 mW | +0.0195 mW | -19.8% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| TC | Setup WNS | Baseline | -284.626 ps | -489.484 ps | +204.858 ps | +41.9% | — |
| TC | Setup TNS | Baseline | -176830 ps | -277074 ps | +100244 ps | +36.2% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">251 mW</span> | 231 mW | +20 mW | -8.7% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.184 mW</span> | 0.153 mW | +0.031 mW | -20.3% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| WC | Setup WNS | Baseline | -450.919 ps | -757.087 ps | +306.168 ps | +40.4% | — |
| WC | Setup TNS | Baseline | -293879 ps | -456033 ps | +162154 ps | +35.6% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">213.6 mW</span> | 191.7 mW | +21.9 mW | -11.4% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.17 mW</span> | 0.978 mW | +0.192 mW | -19.6% | — |
| WC | Slew violations | Baseline | 0 ps | 2186.71 ps | -2186.71 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | <span style="color:#c62828">-12.5289 ps</span> | -28.4233 ps | +15.8944 ps | +55.9% | -2.52885 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | <span style="color:#c62828">-1799.63 ps</span> | -51937.7 ps | +50138.1 ps | +96.5% | -799.625 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | -1.10847 ps | -23.1858 ps | +22.0773 ps | +95.2% | +8.89153 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | -1.7738 ps | -24357.8 ps | +24356.1 ps | +100.0% | +998.226 ps（門檻 -1000 ps） |
| TC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC_test | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| WC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Hold WNS | Baseline | 0 ps | -13.499 ps | +13.499 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC_test | Hold TNS | Baseline | 0 ps | -874.924 ps | +874.924 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC_test | Slew violations | Baseline | 0 ps | 2186.71 ps | -2186.71 ps | +100.0% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| 全案 | 平均位移 | Resizer | 0.0299751 µm | 0.0299751 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 376.151 s | 376.151 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 849.92 s | 849.92 s | +0 s | -0.0% | — |

## jpeg

**Case 分數：+0.773472**

MCMM 加了 **0.773472 分**，全案項目 不加不扣分。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-setup) | <span style="color:#08783f">+0.754157</span> | 94.1% | - |
| [Power](#jpeg-power) | **<span style="color:#c62828">-0.014019</span>** | 1.7% | 扣分分散在多個 scenario |
| [Hold](#jpeg-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-erc) | <span style="color:#08783f">+0.033333</span> | 4.2% | - |
| [Runtime](#jpeg-runtime) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Displacement](#jpeg-displacement) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [Overflow](#jpeg-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.235972</span> | 30.5% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.258967</span> | 33.5% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.278532</span> | 36.0% |

### jpeg Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.110461</span> (14.6%) | <span style="color:#08783f">+0.130050</span> (17.2%) | <span style="color:#08783f">+0.240511</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.119197</span> (15.8%) | <span style="color:#08783f">+0.144276</span> (19.1%) | <span style="color:#08783f">+0.263473</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.115579</span> (15.3%) | <span style="color:#08783f">+0.134594</span> (17.8%) | <span style="color:#08783f">+0.250173</span> |

### jpeg Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000871</span> (6.2%) | <span style="color:#c62828">-0.003668</span> (26.2%) | <span style="color:#c62828">-0.004539</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000802</span> (5.7%) | <span style="color:#c62828">-0.003704</span> (26.4%) | <span style="color:#c62828">-0.004506</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.001156</span> (8.2%) | <span style="color:#c62828">-0.003819</span> (27.2%) | <span style="color:#c62828">-0.004974</span> |

### jpeg Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### jpeg ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.033333</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.033333</span> |

### jpeg Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#6b7280">+0.000000</span> |

### jpeg Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#6b7280">+0.000000</span> |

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
| BC | Setup WNS | Baseline | -210.275 ps | -344.796 ps | +134.521 ps | +39.0% | — |
| BC | Setup TNS | Baseline | -128554 ps | -192268 ps | +63714.5 ps | +33.1% | — |
| BC | Hold WNS | Baseline | -3.63358 ps | -10.2152 ps | +6.58161 ps | +64.4% | +6.36642 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -24.0195 ps | -5162.4 ps | +5138.38 ps | +99.5% | +975.981 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">219.5 mW</span> | 208.6 mW | +10.9 mW | -5.2% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.107 mW</span> | 0.0877 mW | +0.0193 mW | -22.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -274.36 ps | -483.732 ps | +209.373 ps | +43.3% | — |
| TC | Setup TNS | Baseline | -172408 ps | -268377 ps | +95969.3 ps | +35.8% | — |
| TC | Hold WNS | Baseline | 0 ps | -4.63563 ps | +4.63563 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -83.8328 ps | +83.8328 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">165.5 mW</span> | 157.9 mW | +7.6 mW | -4.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.165 mW</span> | 0.135 mW | +0.03 mW | -22.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -445.021 ps | -746.404 ps | +301.383 ps | +40.4% | — |
| WC | Setup TNS | Baseline | -289189 ps | -442684 ps | +153496 ps | +34.7% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">138.8 mW</span> | 129.8 mW | +9 mW | -6.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.03 mW</span> | 0.838 mW | +0.192 mW | -22.9% | — |
| WC | Slew violations | Baseline | 0 ps | 2157.12 ps | -2157.12 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.00620839 µm | 0.00620839 µm | +0 µm | -0.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 139.465 s | 139.465 s | +0 s | -0.0% | — |
| 全案 | Flow Runtime | Resizer | 470.529 s | 470.529 s | +0 s | -0.0% | — |
