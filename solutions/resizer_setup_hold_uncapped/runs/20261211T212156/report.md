# 跑分報表

Run: 20261211T212156

**六案總分: +6.333358** (6/6)

內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。

**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。

全案項目包含 Runtime、Displacement 和 Overflow。

**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。

## 總覽

總分＝各 case 分數加總（每案權重 1）。

| Case | 分數 | 影響占比 | 最大扣分項 | 主要扣分 scenario | 狀態 |
| --- | --- | --- | --- | --- | --- |
| [aes](#aes) | <span style="color:#08783f">+0.753300</span> | 11.9% | **[Displacement <span style="color:#c62828">-0.136379</span>](#aes-displacement)** | - | PASS |
| [aes-scan](#aes-scan) | <span style="color:#08783f">+0.755583</span> | 11.9% | **[Displacement <span style="color:#c62828">-0.090422</span>](#aes-scan-displacement)** | - | PASS |
| [nyuzi](#nyuzi) | <span style="color:#08783f">+1.109981</span> | 17.5% | **[Displacement <span style="color:#c62828">-0.009970</span>](#nyuzi-displacement)** | - | PASS |
| [coralnpu](#coralnpu) | <span style="color:#08783f">+1.149769</span> | 18.2% | **[Hold <span style="color:#c62828">-0.205165</span>](#coralnpu-hold)** | BC | PASS |
| [jpeg](#jpeg) | <span style="color:#08783f">+1.199834</span> | 18.9% | **[Displacement <span style="color:#c62828">-0.144321</span>](#jpeg-displacement)** | - | PASS |
| [jpeg-scan](#jpeg-scan) | <span style="color:#08783f">+1.364891</span> | 21.6% | **[Displacement <span style="color:#c62828">-0.056440</span>](#jpeg-scan-displacement)** | - | PASS |

## aes

**Case 分數：+0.753300**

MCMM 加了 **0.901951 分**，全案項目 扣了 **0.148651 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-setup) | <span style="color:#08783f">+0.952950</span> | 78.2% | - |
| [Power](#aes-power) | <span style="color:#c62828">-0.084332</span> | 6.9% | 扣分分散在多個 scenario |
| [Hold](#aes-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-erc) | <span style="color:#08783f">+0.033333</span> | 2.7% | - |
| [Runtime](#aes-runtime) | <span style="color:#c62828">-0.012272</span> | 1.0% | - |
| [Displacement](#aes-displacement) | **<span style="color:#c62828">-0.136379</span>** | 11.2% | - |
| [Overflow](#aes-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.214146</span> | 23.7% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.293195</span> | 32.5% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.394610</span> | 43.8% |

### aes Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.134383</span> (14.1%) | <span style="color:#08783f">+0.107945</span> (11.3%) | <span style="color:#08783f">+0.242329</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.165131</span> (17.3%) | <span style="color:#08783f">+0.156053</span> (16.4%) | <span style="color:#08783f">+0.321184</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.188109</span> (19.7%) | <span style="color:#08783f">+0.201329</span> (21.1%) | <span style="color:#08783f">+0.389437</span> |

### aes Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.005000</span> (5.9%) | <span style="color:#c62828">-0.023182</span> (27.5%) | <span style="color:#c62828">-0.028182</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.004558</span> (5.4%) | <span style="color:#c62828">-0.023431</span> (27.8%) | <span style="color:#c62828">-0.027989</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.005727</span> (6.8%) | <span style="color:#c62828">-0.022433</span> (26.6%) | <span style="color:#c62828">-0.028161</span> |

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
| Runtime | <span style="color:#c62828">-0.012272</span> |

### aes Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.136379</span> |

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
| BC | Setup WNS | Baseline | -134.321 ps | -198.651 ps | +64.33 ps | +32.4% | — |
| BC | Setup TNS | Baseline | -19309.3 ps | -32352 ps | +13042.7 ps | +40.3% | — |
| BC | Hold WNS | Baseline | -1.52887 ps | -18.5681 ps | +17.0393 ps | +91.8% | +8.47113 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -2.51947 ps | -1379.75 ps | +1377.23 ps | +99.8% | +997.481 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">325 mW</span> | 250 mW | +75 mW | -30.0% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0581 mW</span> | 0.0243 mW | +0.0338 mW | -139.1% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -150.465 ps | -282.913 ps | +132.448 ps | +46.8% | — |
| TC | Setup TNS | Baseline | -22477.6 ps | -44544.6 ps | +22067.1 ps | +49.5% | — |
| TC | Hold WNS | Baseline | -5.04377 ps | -7.73359 ps | +2.68982 ps | +34.8% | +4.95623 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -199.002 ps | -226.772 ps | +27.7697 ps | +12.2% | +800.998 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">237 mW</span> | 186.1 mW | +50.9 mW | -27.4% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0907 mW</span> | 0.0377 mW | +0.053 mW | -140.6% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -175.942 ps | -444.28 ps | +268.339 ps | +60.4% | — |
| WC | Setup TNS | Baseline | -28530.9 ps | -65486.7 ps | +36955.8 ps | +56.4% | — |
| WC | Hold WNS | Baseline | -3.85217 ps | -3.85519 ps | +0.00302536 ps | +0.1% | +6.14783 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -65.6526 ps | -68.113 ps | +2.46041 ps | +3.6% | +934.347 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">208.4 mW</span> | 155.1 mW | +53.3 mW | -34.4% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.556 mW</span> | 0.237 mW | +0.319 mW | -134.6% | — |
| WC | Slew violations | Baseline | 0 ps | 1565.05 ps | -1565.05 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0270202 µm</span> | 0.00724798 µm | +0.0197722 µm | -272.8% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | <span style="color:#c62828">127.262 s</span> | 83.357 s | +43.9047 s | -52.7% | — |
| 全案 | Flow Runtime | Resizer | 183.652 s | 255.523 s | -71.871 s | +28.1% | — |

## aes-scan

**Case 分數：+0.755583**

MCMM 加了 **0.882379 分**，全案項目 扣了 **0.126797 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-scan-setup) | <span style="color:#08783f">+0.922086</span> | 79.8% | - |
| [Power](#aes-scan-power) | <span style="color:#c62828">-0.073040</span> | 6.3% | 扣分分散在多個 scenario |
| [Hold](#aes-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-scan-erc) | <span style="color:#08783f">+0.033333</span> | 2.9% | - |
| [Runtime](#aes-scan-runtime) | <span style="color:#c62828">-0.036375</span> | 3.1% | - |
| [Displacement](#aes-scan-displacement) | **<span style="color:#c62828">-0.090422</span>** | 7.8% | - |
| [Overflow](#aes-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.212604</span> | 24.1% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.286263</span> | 32.4% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.383512</span> | 43.5% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### aes-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.126328</span> (13.7%) | <span style="color:#08783f">+0.110609</span> (12.0%) | <span style="color:#08783f">+0.236936</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.152059</span> (16.5%) | <span style="color:#08783f">+0.158343</span> (17.2%) | <span style="color:#08783f">+0.310402</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.174233</span> (18.9%) | <span style="color:#08783f">+0.200515</span> (21.7%) | <span style="color:#08783f">+0.374747</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.004812</span> (6.6%) | <span style="color:#c62828">-0.019520</span> (26.7%) | <span style="color:#c62828">-0.024332</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.004472</span> (6.1%) | <span style="color:#c62828">-0.019667</span> (26.9%) | <span style="color:#c62828">-0.024139</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.005587</span> (7.6%) | <span style="color:#c62828">-0.018981</span> (26.0%) | <span style="color:#c62828">-0.024569</span> |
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
| BC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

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
| Runtime | <span style="color:#c62828">-0.036375</span> |

### aes-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.090422</span> |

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
| BC | Setup WNS | Baseline | -140.109 ps | -209.689 ps | +69.5798 ps | +33.2% | — |
| BC | Setup TNS | Baseline | -22449 ps | -36148.8 ps | +13699.8 ps | +37.9% | — |
| BC | Hold WNS | Baseline | -0.0348471 ps | -9.5544 ps | +9.51955 ps | +99.6% | +9.96515 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -0.0348471 ps | -321.092 ps | +321.057 ps | +100.0% | +999.965 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">366 mW</span> | 284 mW | +82 mW | -28.9% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0558 mW</span> | 0.0257 mW | +0.0301 mW | -117.1% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -164.111 ps | -312.61 ps | +148.499 ps | +47.5% | — |
| TC | Setup TNS | Baseline | -27123.3 ps | -49875.2 ps | +22751.9 ps | +45.6% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">268 mW</span> | 211.3 mW | +56.7 mW | -26.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0872 mW</span> | 0.04 mW | +0.0472 mW | -118.0% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -196.922 ps | -494.211 ps | +297.289 ps | +60.2% | — |
| WC | Setup TNS | Baseline | -34696.4 ps | -72692.9 ps | +37996.5 ps | +52.3% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">235 mW</span> | 176 mW | +59 mW | -33.5% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.539 mW</span> | 0.252 mW | +0.287 mW | -113.9% | — |
| WC | Slew violations | Baseline | 0 ps | 1454.27 ps | -1454.27 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -0.391062 ps | -42.3246 ps | +41.9335 ps | +99.1% | +9.60894 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -0.492828 ps | -14317.9 ps | +14317.4 ps | +100.0% | +999.507 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | 0 ps | -37.2706 ps | +37.2706 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | 0 ps | -9242.65 ps | +9242.65 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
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
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0447622 µm</span> | 0.0159378 µm | +0.0288244 µm | -180.9% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | <span style="color:#c62828">260.93 s</span> | 151.278 s | +109.652 s | -72.5% | — |
| 全案 | Flow Runtime | Resizer | <span style="color:#c62828">327.981 s</span> | 327.113 s | +0.868492 s | -0.3% | — |

## nyuzi

**Case 分數：+1.109981**

MCMM 加了 **1.051946 分**，全案項目 加了 **0.058036 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#nyuzi-setup) | <span style="color:#08783f">+0.895017</span> | 79.0% | - |
| [Power](#nyuzi-power) | <span style="color:#c62828">-0.001579</span> | 0.1% | 扣分分散在多個 scenario |
| [Hold](#nyuzi-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#nyuzi-erc) | <span style="color:#08783f">+0.158507</span> | 14.0% | - |
| [Runtime](#nyuzi-runtime) | <span style="color:#08783f">+0.068006</span> | 6.0% | - |
| [Displacement](#nyuzi-displacement) | **<span style="color:#c62828">-0.009970</span>** | 0.9% | - |
| [Overflow](#nyuzi-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### nyuzi MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.244237</span> | 23.2% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.370350</span> | 35.2% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.437358</span> | 41.6% |

### nyuzi Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.090984</span> (10.2%) | <span style="color:#08783f">+0.114484</span> (12.8%) | <span style="color:#08783f">+0.205468</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.136874</span> (15.3%) | <span style="color:#08783f">+0.176036</span> (19.7%) | <span style="color:#08783f">+0.312910</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.164360</span> (18.4%) | <span style="color:#08783f">+0.212279</span> (23.7%) | <span style="color:#08783f">+0.376639</span> |

### nyuzi Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000304</span> (19.3%) | <span style="color:#c62828">-0.000105</span> (6.6%) | <span style="color:#c62828">-0.000409</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000268</span> (17.0%) | <span style="color:#c62828">-0.000158</span> (10.0%) | <span style="color:#c62828">-0.000426</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000214</span> (13.5%) | <span style="color:#c62828">-0.000531</span> (33.6%) | <span style="color:#c62828">-0.000744</span> |

### nyuzi Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### nyuzi ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.005844</span> (3.7%) | <span style="color:#08783f">+0.033333</span> (21.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.039177</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.024533</span> (15.5%) | <span style="color:#08783f">+0.033333</span> (21.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.057866</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.028130</span> (17.7%) | <span style="color:#08783f">+0.033333</span> (21.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.061464</span> |

### nyuzi Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.068006</span> |

### nyuzi Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.009970</span> |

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
| BC | Setup WNS | Baseline | -358.599 ps | -546.189 ps | +187.59 ps | +34.3% | — |
| BC | Setup TNS | Baseline | -1.30809e+06 ps | -1.79918e+06 ps | +491090 ps | +27.3% | — |
| BC | Hold WNS | Baseline | -2.64916 ps | -49.0764 ps | +46.4272 ps | +94.6% | +7.35084 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -16.5801 ps | -444158 ps | +444141 ps | +100.0% | +983.42 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">759.2 mW</span> | 745.6 mW | +13.6 mW | -1.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">8.02 mW</span> | 7.97 mW | +0.05 mW | -0.6% | — |
| BC | Slew violations | Baseline | 652.93 ps | 791.74 ps | -138.81 ps | +17.5% | — |
| BC | Capacitance violations | Baseline | 0 fF | 2.73091 fF | -2.73091 fF | +100.0% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -386.264 ps | -818.545 ps | +432.28 ps | +52.8% | — |
| TC | Setup TNS | Baseline | -1.53023e+06 ps | -2.59635e+06 ps | +1.06611e+06 ps | +41.1% | — |
| TC | Hold WNS | Baseline | 0 ps | -45.1238 ps | +45.1238 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -245065 ps | +245065 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">681.7 mW</span> | 670.9 mW | +10.8 mW | -1.6% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">8.53 mW</span> | 8.45 mW | +0.08 mW | -0.9% | — |
| TC | Slew violations | Baseline | 847.534 ps | 3210.19 ps | -2362.66 ps | +73.6% | — |
| TC | Capacitance violations | Baseline | 0 fF | 6.97963 fF | -6.97963 fF | +100.0% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -468.984 ps | -1291.39 ps | +822.402 ps | +63.7% | — |
| WC | Setup TNS | Baseline | -2.14345e+06 ps | -4.22838e+06 ps | +2.08493e+06 ps | +49.3% | — |
| WC | Hold WNS | Baseline | 0 ps | -34.2862 ps | +34.2862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -47053.6 ps | +47053.6 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">664 mW</span> | 655.6 mW | +8.4 mW | -1.3% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">16.2 mW</span> | 15.7 mW | +0.5 mW | -3.2% | — |
| WC | Slew violations | Baseline | 77526.6 ps | 496676 ps | -419150 ps | +84.4% | — |
| WC | Capacitance violations | Baseline | 0 fF | 47.9769 fF | -47.9769 fF | +100.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0290949 µm</span> | 0.0242577 µm | +0.0048372 µm | -19.9% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 1017.66 s | 2717.59 s | -1699.93 s | +62.6% | — |
| 全案 | Flow Runtime | Resizer | 1848.83 s | 6965.89 s | -5117.07 s | +73.5% | — |

## coralnpu

**Case 分數：+1.149769**

MCMM 加了 **1.085964 分**，全案項目 加了 **0.063805 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#coralnpu-setup) | <span style="color:#08783f">+1.248718</span> | 79.8% | - |
| [Power](#coralnpu-power) | <span style="color:#c62828">-0.001293</span> | 0.1% | 扣分分散在多個 scenario |
| [Hold](#coralnpu-hold) | **<span style="color:#c62828">-0.205165</span>** | 13.1% | BC |
| [ERC](#coralnpu-erc) | <span style="color:#08783f">+0.043705</span> | 2.8% | - |
| [Runtime](#coralnpu-runtime) | <span style="color:#08783f">+0.064899</span> | 4.1% | - |
| [Displacement](#coralnpu-displacement) | <span style="color:#c62828">-0.001095</span> | 0.1% | - |
| [Overflow](#coralnpu-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### coralnpu MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.153328</span> | 14.1% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.424636</span> | 39.1% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.508000</span> | 46.8% |

### coralnpu Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.158482</span> (12.7%) | <span style="color:#08783f">+0.187101</span> (15.0%) | <span style="color:#08783f">+0.345583</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.206399</span> (16.5%) | <span style="color:#08783f">+0.209282</span> (16.8%) | <span style="color:#08783f">+0.415681</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.251103</span> (20.1%) | <span style="color:#08783f">+0.236351</span> (18.9%) | <span style="color:#08783f">+0.487454</span> |

### coralnpu Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000153</span> (11.9%) | <span style="color:#c62828">-0.000287</span> (22.2%) | <span style="color:#c62828">-0.000441</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000167</span> (12.9%) | <span style="color:#c62828">-0.000226</span> (17.5%) | <span style="color:#c62828">-0.000393</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000157</span> (12.1%) | <span style="color:#c62828">-0.000303</span> (23.4%) | <span style="color:#c62828">-0.000460</span> |

### coralnpu Hold

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.205165</span> (100.0%) | <span style="color:#c62828">-0.205165</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.011811</span> (21.1%) | <span style="color:#08783f">+0.001540</span> (2.7%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.013351</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.012166</span> (21.7%) | <span style="color:#c62828">-0.002818</span> (5.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.009348</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.024369</span> (43.5%) | <span style="color:#c62828">-0.003364</span> (6.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.021005</span> |

### coralnpu Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.064899</span> |

### coralnpu Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.001095</span> |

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
| BC | Setup WNS | Baseline | -545.742 ps | -1244 ps | +698.263 ps | +56.1% | — |
| BC | Setup TNS | Baseline | -5.85433e+06 ps | -1.11606e+07 ps | +5.30627e+06 ps | +47.5% | — |
| BC | Hold WNS | Baseline | <span style="color:#c62828">-16.1556 ps</span> | -34.3035 ps | +18.1479 ps | +52.9% | -6.15558 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -50.6677 ps | -814101 ps | +814051 ps | +100.0% | +949.332 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">1206 mW</span> | 1195 mW | +11 mW | -0.9% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">2.95 mW</span> | 2.9 mW | +0.05 mW | -1.7% | — |
| BC | Slew violations | Baseline | 43625.4 ps | 67566.9 ps | -23941.4 ps | +35.4% | — |
| BC | Capacitance violations | Baseline | 228.945 fF | 240.033 fF | -11.0883 fF | +4.6% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -629.423 ps | -1691.29 ps | +1061.87 ps | +62.8% | — |
| TC | Setup TNS | Baseline | -4.80901e+06 ps | -1.26286e+07 ps | +7.81961e+06 ps | +61.9% | — |
| TC | Hold WNS | Baseline | 0 ps | -25.0251 ps | +25.0251 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -304434 ps | +304434 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">906 mW</span> | 897 mW | +9 mW | -1.0% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">4.49 mW</span> | 4.43 mW | +0.06 mW | -1.4% | — |
| TC | Slew violations | Baseline | 62177.7 ps | 97914.2 ps | -35736.5 ps | +36.5% | — |
| TC | Capacitance violations | Baseline | <span style="color:#c62828">226.129 fF</span> | 208.505 fF | +17.6242 fF | -8.5% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -745.667 ps | -2562.89 ps | +1817.23 ps | +70.9% | — |
| WC | Setup TNS | Baseline | -3.73319e+06 ps | -1.51331e+07 ps | +1.13999e+07 ps | +75.3% | — |
| WC | Hold WNS | Baseline | 0 ps | -12.4531 ps | +12.4531 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -452.07 ps | +452.07 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">752 mW</span> | 745 mW | +7 mW | -0.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">28 mW</span> | 27.5 mW | +0.5 mW | -1.8% | — |
| WC | Slew violations | Baseline | 280136 ps | 1.04168e+06 ps | -761543 ps | +73.1% | — |
| WC | Capacitance violations | Baseline | <span style="color:#c62828">223.463 fF</span> | 202.98 fF | +20.4834 fF | -10.1% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0425726 µm</span> | 0.0416606 µm | +0.000912015 µm | -2.2% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 7599.92 s | 21830.6 s | -14230.7 s | +65.2% | — |
| 全案 | Flow Runtime | Resizer | 14620.5 s | 41314.7 s | -26694.2 s | +64.6% | — |

## jpeg

**Case 分數：+1.199834**

MCMM 加了 **1.387840 分**，全案項目 扣了 **0.188006 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-setup) | <span style="color:#08783f">+1.382039</span> | 84.7% | - |
| [Power](#jpeg-power) | <span style="color:#c62828">-0.027532</span> | 1.7% | 扣分分散在多個 scenario |
| [Hold](#jpeg-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-erc) | <span style="color:#08783f">+0.033333</span> | 2.0% | - |
| [Runtime](#jpeg-runtime) | <span style="color:#c62828">-0.043685</span> | 2.7% | - |
| [Displacement](#jpeg-displacement) | **<span style="color:#c62828">-0.144321</span>** | 8.8% | - |
| [Overflow](#jpeg-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.416621</span> | 30.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.469383</span> | 33.8% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.501836</span> | 36.2% |

### jpeg Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.224319</span> (16.2%) | <span style="color:#08783f">+0.201164</span> (14.6%) | <span style="color:#08783f">+0.425483</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.249184</span> (18.0%) | <span style="color:#08783f">+0.229172</span> (16.6%) | <span style="color:#08783f">+0.478356</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.248179</span> (18.0%) | <span style="color:#08783f">+0.230021</span> (16.6%) | <span style="color:#08783f">+0.478200</span> |

### jpeg Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.001774</span> (6.4%) | <span style="color:#c62828">-0.007089</span> (25.7%) | <span style="color:#c62828">-0.008862</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.001689</span> (6.1%) | <span style="color:#c62828">-0.007284</span> (26.5%) | <span style="color:#c62828">-0.008973</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.002298</span> (8.3%) | <span style="color:#c62828">-0.007399</span> (26.9%) | <span style="color:#c62828">-0.009697</span> |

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
| Runtime | <span style="color:#c62828">-0.043685</span> |

### jpeg Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.144321</span> |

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
| BC | Setup WNS | Baseline | -136.715 ps | -344.796 ps | +208.081 ps | +60.3% | — |
| BC | Setup TNS | Baseline | -62879.9 ps | -192268 ps | +129388 ps | +67.3% | — |
| BC | Hold WNS | Baseline | -3.63357 ps | -10.2152 ps | +6.58162 ps | +64.4% | +6.36643 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -13.2737 ps | -5162.4 ps | +5149.13 ps | +99.7% | +986.726 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">230.8 mW</span> | 208.6 mW | +22.2 mW | -10.6% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.125 mW</span> | 0.0877 mW | +0.0373 mW | -42.5% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -151.159 ps | -483.732 ps | +332.574 ps | +68.8% | — |
| TC | Setup TNS | Baseline | -67751.5 ps | -268377 ps | +200625 ps | +74.8% | — |
| TC | Hold WNS | Baseline | 0 ps | -4.63563 ps | +4.63563 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -83.8328 ps | +83.8328 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">173.9 mW</span> | 157.9 mW | +16 mW | -10.1% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.194 mW</span> | 0.135 mW | +0.059 mW | -43.7% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -231.339 ps | -746.404 ps | +515.066 ps | +69.0% | — |
| WC | Setup TNS | Baseline | -113090 ps | -442684 ps | +329594 ps | +74.5% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">147.7 mW</span> | 129.8 mW | +17.9 mW | -13.8% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.21 mW</span> | 0.838 mW | +0.372 mW | -44.4% | — |
| WC | Slew violations | Baseline | 0 ps | 2157.12 ps | -2157.12 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0241313 µm</span> | 0.00620839 µm | +0.0179229 µm | -288.7% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | <span style="color:#c62828">284.916 s</span> | 139.465 s | +145.451 s | -104.3% | — |
| 全案 | Flow Runtime | Resizer | 390.906 s | 470.529 s | -79.623 s | +16.9% | — |

## jpeg-scan

**Case 分數：+1.364891**

MCMM 加了 **1.456052 分**，全案項目 扣了 **0.091161 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-scan-setup) | <span style="color:#08783f">+1.349571</span> | 84.3% | - |
| [Power](#jpeg-scan-power) | <span style="color:#c62828">-0.026853</span> | 1.7% | 扣分分散在多個 scenario |
| [Hold](#jpeg-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-scan-erc) | <span style="color:#08783f">+0.133333</span> | 8.3% | - |
| [Runtime](#jpeg-scan-runtime) | <span style="color:#c62828">-0.034721</span> | 2.2% | - |
| [Displacement](#jpeg-scan-displacement) | **<span style="color:#c62828">-0.056440</span>** | 3.5% | - |
| [Overflow](#jpeg-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.440694</span> | 30.3% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.492592</span> | 33.8% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.522765</span> | 35.9% |
| BC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| TC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |
| WC_test | scan test | 0.000000 | 0.166667 | <span style="color:#6b7280">+0.000000</span> | 0.0% |

### jpeg-scan Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.216440</span> (16.0%) | <span style="color:#08783f">+0.199464</span> (14.8%) | <span style="color:#08783f">+0.415904</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.242414</span> (18.0%) | <span style="color:#08783f">+0.225687</span> (16.7%) | <span style="color:#08783f">+0.468101</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.240238</span> (17.8%) | <span style="color:#08783f">+0.225328</span> (16.7%) | <span style="color:#08783f">+0.465566</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.002706</span> (10.1%) | <span style="color:#c62828">-0.005838</span> (21.7%) | <span style="color:#c62828">-0.008543</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.002742</span> (10.2%) | <span style="color:#c62828">-0.006100</span> (22.7%) | <span style="color:#c62828">-0.008842</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.003469</span> (12.9%) | <span style="color:#c62828">-0.005999</span> (22.3%) | <span style="color:#c62828">-0.009468</span> |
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
| BC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| BC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.166667 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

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
| Runtime | <span style="color:#c62828">-0.034721</span> |

### jpeg-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.056440</span> |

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
| BC | Setup WNS | Baseline | -140.85 ps | -350.714 ps | +209.864 ps | +59.8% | — |
| BC | Setup TNS | Baseline | -69412.8 ps | -197937 ps | +128524 ps | +64.9% | — |
| BC | Hold WNS | Baseline | 0 ps | -1.53862 ps | +1.53862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | 0 ps | -11.6121 ps | +11.6121 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">358 mW</span> | 308 mW | +50 mW | -16.2% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.133 mW</span> | 0.0985 mW | +0.0345 mW | -35.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| TC | Setup WNS | Baseline | -158.074 ps | -489.484 ps | +331.411 ps | +67.7% | — |
| TC | Setup TNS | Baseline | -75574.4 ps | -277074 ps | +201499 ps | +72.7% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">269 mW</span> | 231 mW | +38 mW | -16.5% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.209 mW</span> | 0.153 mW | +0.056 mW | -36.6% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| WC | Setup WNS | Baseline | -245.308 ps | -757.087 ps | +511.779 ps | +67.6% | — |
| WC | Setup TNS | Baseline | -127364 ps | -456033 ps | +328670 ps | +72.1% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">231.6 mW</span> | 191.7 mW | +39.9 mW | -20.8% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.33 mW</span> | 0.978 mW | +0.352 mW | -36.0% | — |
| WC | Slew violations | Baseline | 0 ps | 2186.71 ps | -2186.71 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -5.14261 ps | -28.4233 ps | +23.2807 ps | +81.9% | +4.85739 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -30.0966 ps | -51937.7 ps | +51907.6 ps | +99.9% | +969.903 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | 0 ps | -23.1858 ps | +23.1858 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | 0 ps | -24357.8 ps | +24357.8 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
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
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.063812 µm</span> | 0.0299751 µm | +0.0338369 µm | -112.9% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | <span style="color:#c62828">643.585 s</span> | 376.151 s | +267.434 s | -71.1% | — |
| 全案 | Flow Runtime | Resizer | 835.852 s | 849.92 s | -14.0682 s | +1.7% | — |
