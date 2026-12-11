# 跑分報表

Run: 20261211T104552

**六案總分: +4.502618** (6/6)

內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。

**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。

全案項目包含 Runtime、Displacement 和 Overflow。

**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。

## 總覽

總分＝各 case 分數加總（每案權重 1）。

| Case | 分數 | 影響占比 | 最大扣分項 | 主要扣分 scenario | 狀態 |
| --- | --- | --- | --- | --- | --- |
| [aes-scan](#aes-scan) | <span style="color:#08783f">+0.606806</span> | 13.5% | **[Power <span style="color:#c62828">-0.055796</span>](#aes-scan-power)** | 扣分分散在多個 scenario | PASS |
| [aes](#aes) | <span style="color:#08783f">+0.636549</span> | 14.1% | **[Power <span style="color:#c62828">-0.057726</span>](#aes-power)** | 扣分分散在多個 scenario | PASS |
| [coralnpu](#coralnpu) | <span style="color:#08783f">+0.692018</span> | 15.4% | **[Power <span style="color:#c62828">-0.001050</span>](#coralnpu-power)** | 扣分分散在多個 scenario | PASS |
| [nyuzi](#nyuzi) | <span style="color:#08783f">+0.821136</span> | 18.2% | **[Displacement <span style="color:#c62828">-0.008085</span>](#nyuzi-displacement)** | - | PASS |
| [jpeg](#jpeg) | <span style="color:#08783f">+0.835880</span> | 18.6% | **[Power <span style="color:#c62828">-0.014019</span>](#jpeg-power)** | 扣分分散在多個 scenario | PASS |
| [jpeg-scan](#jpeg-scan) | <span style="color:#08783f">+0.910228</span> | 20.2% | **[Displacement <span style="color:#c62828">-0.022632</span>](#jpeg-scan-displacement)** | - | PASS |

## aes-scan

**Case 分數：+0.606806**

MCMM 加了 **0.596196 分**，全案項目 加了 **0.010610 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-scan-setup) | <span style="color:#08783f">+0.618660</span> | 76.9% | - |
| [Power](#aes-scan-power) | **<span style="color:#c62828">-0.055796</span>** | 6.9% | 扣分分散在多個 scenario |
| [Hold](#aes-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-scan-erc) | <span style="color:#08783f">+0.033333</span> | 4.1% | - |
| [Runtime](#aes-scan-runtime) | <span style="color:#08783f">+0.053555</span> | 6.7% | - |
| [Displacement](#aes-scan-displacement) | <span style="color:#c62828">-0.042945</span> | 5.3% | - |
| [Overflow](#aes-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.125663</span> | 21.1% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.196683</span> | 33.0% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.273850</span> | 45.9% |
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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.075018</span> (12.1%) | <span style="color:#08783f">+0.069304</span> (11.2%) | <span style="color:#08783f">+0.144322</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.096277</span> (15.6%) | <span style="color:#08783f">+0.118807</span> (19.2%) | <span style="color:#08783f">+0.215084</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.110626</span> (17.9%) | <span style="color:#08783f">+0.148627</span> (24.0%) | <span style="color:#08783f">+0.259253</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.003873</span> (6.9%) | <span style="color:#c62828">-0.014786</span> (26.5%) | <span style="color:#c62828">-0.018659</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.003526</span> (6.3%) | <span style="color:#c62828">-0.014875</span> (26.7%) | <span style="color:#c62828">-0.018401</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.004451</span> (8.0%) | <span style="color:#c62828">-0.014286</span> (25.6%) | <span style="color:#c62828">-0.018736</span> |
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
| Runtime | <span style="color:#08783f">+0.053555</span> |

### aes-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.042945</span> |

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
| BC | Setup WNS | Baseline | -166.092 ps | -209.689 ps | +43.5968 ps | +20.8% | — |
| BC | Setup TNS | Baseline | -28013.4 ps | -36148.8 ps | +8135.43 ps | +22.5% | — |
| BC | Hold WNS | Baseline | -0.0477951 ps | -9.5544 ps | +9.5066 ps | +99.5% | +9.9522 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -0.0477951 ps | -321.092 ps | +321.044 ps | +100.0% | +999.952 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">350 mW</span> | 284 mW | +66 mW | -23.2% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0485 mW</span> | 0.0257 mW | +0.0228 mW | -88.7% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -201.19 ps | -312.61 ps | +111.42 ps | +35.6% | — |
| TC | Setup TNS | Baseline | -35469.6 ps | -49875.2 ps | +14405.6 ps | +28.9% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">256 mW</span> | 211.3 mW | +44.7 mW | -21.2% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0757 mW</span> | 0.04 mW | +0.0357 mW | -89.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -273.852 ps | -494.211 ps | +220.359 ps | +44.6% | — |
| WC | Setup TNS | Baseline | -48567.7 ps | -72692.9 ps | +24125.2 ps | +33.2% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">223 mW</span> | 176 mW | +47 mW | -26.7% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.468 mW</span> | 0.252 mW | +0.216 mW | -85.7% | — |
| WC | Slew violations | Baseline | 0 ps | 1454.27 ps | -1454.27 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -0.393338 ps | -42.3246 ps | +41.9312 ps | +99.1% | +9.60666 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -0.749706 ps | -14317.9 ps | +14317.1 ps | +100.0% | +999.25 ps（門檻 -1000 ps） |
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
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0296276 µm</span> | 0.0159378 µm | +0.0136898 µm | -85.9% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 76.8611 s | 151.278 s | -74.4169 s | +49.2% | — |
| 全案 | Flow Runtime | Resizer | 137.658 s | 327.113 s | -189.455 s | +57.9% | — |

## aes

**Case 分數：+0.636549**

MCMM 加了 **0.568991 分**，全案項目 加了 **0.067558 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-setup) | <span style="color:#08783f">+0.593383</span> | 78.9% | - |
| [Power](#aes-power) | **<span style="color:#c62828">-0.057726</span>** | 7.7% | 扣分分散在多個 scenario |
| [Hold](#aes-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-erc) | <span style="color:#08783f">+0.033333</span> | 4.4% | - |
| [Runtime](#aes-runtime) | <span style="color:#08783f">+0.067051</span> | 8.9% | - |
| [Displacement](#aes-displacement) | <span style="color:#08783f">+0.000507</span> | 0.1% | - |
| [Overflow](#aes-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.119590</span> | 21.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.184029</span> | 32.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.265372</span> | 46.6% |

### aes Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.077693</span> (13.1%) | <span style="color:#08783f">+0.061198</span> (10.3%) | <span style="color:#08783f">+0.138891</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.101850</span> (17.2%) | <span style="color:#08783f">+0.101267</span> (17.1%) | <span style="color:#08783f">+0.203117</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.117503</span> (19.8%) | <span style="color:#08783f">+0.133872</span> (22.6%) | <span style="color:#08783f">+0.251375</span> |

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
| Runtime | <span style="color:#08783f">+0.067051</span> |

### aes Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#08783f">+0.000507</span> |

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
| BC | Setup WNS | Baseline | -162.18 ps | -198.651 ps | +36.4707 ps | +18.4% | — |
| BC | Setup TNS | Baseline | -24811.4 ps | -32352 ps | +7540.59 ps | +23.3% | — |
| BC | Hold WNS | Baseline | -1.52887 ps | -18.5681 ps | +17.0393 ps | +91.8% | +8.47113 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -2.56128 ps | -1379.75 ps | +1377.19 ps | +99.8% | +997.439 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">307 mW</span> | 250 mW | +57 mW | -22.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0469 mW</span> | 0.0243 mW | +0.0226 mW | -93.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -196.964 ps | -282.913 ps | +85.9485 ps | +30.4% | — |
| TC | Setup TNS | Baseline | -30934 ps | -44544.6 ps | +13610.7 ps | +30.6% | — |
| TC | Hold WNS | Baseline | -5.04401 ps | -7.73359 ps | +2.68958 ps | +34.8% | +4.95599 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -199.354 ps | -226.772 ps | +27.4183 ps | +12.1% | +800.646 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">224 mW</span> | 186.1 mW | +37.9 mW | -20.4% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0732 mW</span> | 0.0377 mW | +0.0355 mW | -94.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -265.851 ps | -444.28 ps | +178.43 ps | +40.2% | — |
| WC | Setup TNS | Baseline | -42402 ps | -65486.7 ps | +23084.7 ps | +35.3% | — |
| WC | Hold WNS | Baseline | -3.85243 ps | -3.85519 ps | +0.00276168 ps | +0.1% | +6.14757 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -65.5992 ps | -68.113 ps | +2.51381 ps | +3.7% | +934.401 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">195 mW</span> | 155.1 mW | +39.9 mW | -25.7% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.451 mW</span> | 0.237 mW | +0.214 mW | -90.3% | — |
| WC | Slew violations | Baseline | 0 ps | 1565.05 ps | -1565.05 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0.00717454 µm | 0.00724798 µm | -7.34344e-05 µm | +1.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 29.1362 s | 83.357 s | -54.2208 s | +65.0% | — |
| 全案 | Flow Runtime | Resizer | 79.0684 s | 255.523 s | -176.455 s | +69.1% | — |

## coralnpu

**Case 分數：+0.692018**

MCMM 加了 **0.613859 分**，全案項目 加了 **0.078159 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#coralnpu-setup) | <span style="color:#08783f">+0.615815</span> | 88.3% | - |
| [Power](#coralnpu-power) | **<span style="color:#c62828">-0.001050</span>** | 0.2% | 扣分分散在多個 scenario |
| [Hold](#coralnpu-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#coralnpu-erc) | <span style="color:#c62828">-0.000906</span> | 0.1% | TC |
| [Runtime](#coralnpu-runtime) | <span style="color:#08783f">+0.079085</span> | 11.3% | - |
| [Displacement](#coralnpu-displacement) | <span style="color:#c62828">-0.000925</span> | 0.1% | - |
| [Overflow](#coralnpu-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### coralnpu MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.153696</span> | 25.0% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.197707</span> | 32.2% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.262456</span> | 42.8% |

### coralnpu Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.042402</span> (6.9%) | <span style="color:#08783f">+0.119082</span> (19.3%) | <span style="color:#08783f">+0.161483</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.051558</span> (8.4%) | <span style="color:#08783f">+0.154829</span> (25.1%) | <span style="color:#08783f">+0.206387</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.061244</span> (9.9%) | <span style="color:#08783f">+0.186701</span> (30.3%) | <span style="color:#08783f">+0.247945</span> |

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
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> (—) | <span style="color:#6b7280">+0.000000</span> |

### coralnpu ERC

Metric 權重：Slew 0.1, Capacitance 0.1, Fanout 0.1.

各 metric 欄＝−Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Slew ＋ Capacitance ＋ Fanout。
正規化計分值＝（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Slew | Capacitance | Fanout | 本列合計 |
| --- | --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.005807</span> (12.9%) | <span style="color:#c62828">-0.001625</span> (3.6%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.007432</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.002055</span> (4.6%) | <span style="color:#c62828">-0.006306</span> (14.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.008362</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.021997</span> (49.0%) | <span style="color:#c62828">-0.007109</span> (15.8%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.014888</span> |

### coralnpu Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.079085</span> |

### coralnpu Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.000925</span> |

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
| BC | Setup WNS | Baseline | -799.591 ps | -1244 ps | +444.414 ps | +35.7% | — |
| BC | Setup TNS | Baseline | -9.74091e+06 ps | -1.11606e+07 ps | +1.41969e+06 ps | +12.7% | — |
| BC | Hold WNS | Baseline | -6.58565 ps | -34.3035 ps | +27.7179 ps | +80.8% | +3.41435 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -15.4913 ps | -814101 ps | +814086 ps | +100.0% | +984.509 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">1204 mW</span> | 1195 mW | +9 mW | -0.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">2.94 mW</span> | 2.9 mW | +0.04 mW | -1.4% | — |
| BC | Slew violations | Baseline | <span style="color:#c62828">79338.3 ps</span> | 67566.9 ps | +11771.5 ps | -17.4% | — |
| BC | Capacitance violations | Baseline | <span style="color:#c62828">251.731 fF</span> | 240.033 fF | +11.6981 fF | -4.9% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -905.708 ps | -1691.29 ps | +785.58 ps | +46.4% | — |
| TC | Setup TNS | Baseline | -1.06753e+07 ps | -1.26286e+07 ps | +1.95332e+06 ps | +15.5% | — |
| TC | Hold WNS | Baseline | 0 ps | -25.0251 ps | +25.0251 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -304434 ps | +304434 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">904 mW</span> | 897 mW | +7 mW | -0.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">4.48 mW</span> | 4.43 mW | +0.05 mW | -1.1% | — |
| TC | Slew violations | Baseline | <span style="color:#c62828">103952 ps</span> | 97914.2 ps | +6037.43 ps | -6.2% | — |
| TC | Capacitance violations | Baseline | <span style="color:#c62828">247.951 fF</span> | 208.505 fF | +39.4467 fF | -18.9% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -1127.41 ps | -2562.89 ps | +1435.48 ps | +56.0% | — |
| WC | Setup TNS | Baseline | -1.23527e+07 ps | -1.51331e+07 ps | +2.78045e+06 ps | +18.4% | — |
| WC | Hold WNS | Baseline | 0 ps | -12.4531 ps | +12.4531 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -452.07 ps | +452.07 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">751 mW</span> | 745 mW | +6 mW | -0.8% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">27.9 mW</span> | 27.5 mW | +0.4 mW | -1.5% | — |
| WC | Slew violations | Baseline | 354269 ps | 1.04168e+06 ps | -687410 ps | +66.0% | — |
| WC | Capacitance violations | Baseline | <span style="color:#c62828">246.27 fF</span> | 202.98 fF | +43.2898 fF | -21.3% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0424316 µm</span> | 0.0416606 µm | +0.000771005 µm | -1.9% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 4414.14 s | 21830.6 s | -17416.5 s | +79.8% | — |
| 全案 | Flow Runtime | Resizer | 8928.56 s | 41314.7 s | -32386.2 s | +78.4% | — |

## nyuzi

**Case 分數：+0.821136**

MCMM 加了 **0.745414 分**，全案項目 加了 **0.075722 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#nyuzi-setup) | <span style="color:#08783f">+0.586835</span> | 69.9% | - |
| [Power](#nyuzi-power) | <span style="color:#c62828">-0.001266</span> | 0.2% | 扣分分散在多個 scenario |
| [Hold](#nyuzi-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#nyuzi-erc) | <span style="color:#08783f">+0.159844</span> | 19.0% | - |
| [Runtime](#nyuzi-runtime) | <span style="color:#08783f">+0.083807</span> | 10.0% | - |
| [Displacement](#nyuzi-displacement) | **<span style="color:#c62828">-0.008085</span>** | 1.0% | - |
| [Overflow](#nyuzi-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### nyuzi MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.184507</span> | 24.8% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.262947</span> | 35.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.297959</span> | 40.0% |

### nyuzi Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.052721</span> (9.0%) | <span style="color:#08783f">+0.090759</span> (15.5%) | <span style="color:#08783f">+0.143480</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.082085</span> (14.0%) | <span style="color:#08783f">+0.123728</span> (21.1%) | <span style="color:#08783f">+0.205814</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.096305</span> (16.4%) | <span style="color:#08783f">+0.141237</span> (24.1%) | <span style="color:#08783f">+0.237541</span> |

### nyuzi Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000304</span> (24.0%) | <span style="color:#c62828">-0.000063</span> (5.0%) | <span style="color:#c62828">-0.000367</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000268</span> (21.2%) | <span style="color:#c62828">-0.000099</span> (7.8%) | <span style="color:#c62828">-0.000367</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000214</span> (16.9%) | <span style="color:#c62828">-0.000318</span> (25.2%) | <span style="color:#c62828">-0.000532</span> |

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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.008061</span> (5.0%) | <span style="color:#08783f">+0.033333</span> (20.9%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.041394</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.024167</span> (15.1%) | <span style="color:#08783f">+0.033333</span> (20.9%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.057500</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.027617</span> (17.3%) | <span style="color:#08783f">+0.033333</span> (20.9%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.060950</span> |

### nyuzi Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.083807</span> |

### nyuzi Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.008085</span> |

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
| BC | Setup WNS | Baseline | -397.474 ps | -546.189 ps | +148.714 ps | +27.2% | — |
| BC | Setup TNS | Baseline | -1.51462e+06 ps | -1.79918e+06 ps | +284565 ps | +15.8% | — |
| BC | Hold WNS | Baseline | -2.47619 ps | -49.0764 ps | +46.6002 ps | +95.0% | +7.52381 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -17.0073 ps | -444158 ps | +444141 ps | +100.0% | +982.993 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">759.2 mW</span> | 745.6 mW | +13.6 mW | -1.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">8 mW</span> | 7.97 mW | +0.03 mW | -0.4% | — |
| BC | Slew violations | Baseline | 600.285 ps | 791.74 ps | -191.455 ps | +24.2% | — |
| BC | Capacitance violations | Baseline | 0 fF | 2.73091 fF | -2.73091 fF | +100.0% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -514.713 ps | -818.545 ps | +303.831 ps | +37.1% | — |
| TC | Setup TNS | Baseline | -1.95698e+06 ps | -2.59635e+06 ps | +639367 ps | +24.6% | — |
| TC | Hold WNS | Baseline | 0 ps | -45.1238 ps | +45.1238 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -245065 ps | +245065 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">681.7 mW</span> | 670.9 mW | +10.8 mW | -1.6% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">8.5 mW</span> | 8.45 mW | +0.05 mW | -0.6% | — |
| TC | Slew violations | Baseline | 882.762 ps | 3210.19 ps | -2327.43 ps | +72.5% | — |
| TC | Capacitance violations | Baseline | 0 fF | 6.97963 fF | -6.97963 fF | +100.0% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -744.213 ps | -1291.39 ps | +547.173 ps | +42.4% | — |
| WC | Setup TNS | Baseline | -3.00674e+06 ps | -4.22838e+06 ps | +1.22164e+06 ps | +28.9% | — |
| WC | Hold WNS | Baseline | 0 ps | -34.2862 ps | +34.2862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -47053.6 ps | +47053.6 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">664 mW</span> | 655.6 mW | +8.4 mW | -1.3% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">16 mW</span> | 15.7 mW | +0.3 mW | -1.9% | — |
| WC | Slew violations | Baseline | 85179.7 ps | 496676 ps | -411496 ps | +82.9% | — |
| WC | Capacitance violations | Baseline | 0 fF | 47.9769 fF | -47.9769 fF | +100.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0281805 µm</span> | 0.0242577 µm | +0.00392271 µm | -16.2% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 419.782 s | 2717.59 s | -2297.81 s | +84.6% | — |
| 全案 | Flow Runtime | Resizer | 1179.94 s | 6965.89 s | -5785.95 s | +83.1% | — |

## jpeg

**Case 分數：+0.835880**

MCMM 加了 **0.773683 分**，全案項目 加了 **0.062197 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-setup) | <span style="color:#08783f">+0.754368</span> | 87.2% | - |
| [Power](#jpeg-power) | **<span style="color:#c62828">-0.014019</span>** | 1.6% | 扣分分散在多個 scenario |
| [Hold](#jpeg-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-erc) | <span style="color:#08783f">+0.033333</span> | 3.9% | - |
| [Runtime](#jpeg-runtime) | <span style="color:#08783f">+0.062563</span> | 7.2% | - |
| [Displacement](#jpeg-displacement) | <span style="color:#c62828">-0.000366</span> | 0.0% | - |
| [Overflow](#jpeg-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.235989</span> | 30.5% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.258988</span> | 33.5% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.278705</span> | 36.0% |

### jpeg Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.110479</span> (14.6%) | <span style="color:#08783f">+0.130050</span> (17.2%) | <span style="color:#08783f">+0.240528</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.119218</span> (15.8%) | <span style="color:#08783f">+0.144276</span> (19.1%) | <span style="color:#08783f">+0.263494</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.115591</span> (15.3%) | <span style="color:#08783f">+0.134755</span> (17.9%) | <span style="color:#08783f">+0.250346</span> |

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
| Runtime | <span style="color:#08783f">+0.062563</span> |

### jpeg Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.000366</span> |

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
| BC | Setup TNS | Baseline | -128544 ps | -192268 ps | +63724.6 ps | +33.1% | — |
| BC | Hold WNS | Baseline | -3.63357 ps | -10.2152 ps | +6.58162 ps | +64.4% | +6.36643 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -13.0236 ps | -5162.4 ps | +5149.38 ps | +99.7% | +986.976 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">219.5 mW</span> | 208.6 mW | +10.9 mW | -5.2% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.107 mW</span> | 0.0877 mW | +0.0193 mW | -22.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -274.36 ps | -483.732 ps | +209.373 ps | +43.3% | — |
| TC | Setup TNS | Baseline | -172391 ps | -268377 ps | +95985.9 ps | +35.8% | — |
| TC | Hold WNS | Baseline | 0 ps | -4.63563 ps | +4.63563 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -83.8328 ps | +83.8328 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">165.5 mW</span> | 157.9 mW | +7.6 mW | -4.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.165 mW</span> | 0.135 mW | +0.03 mW | -22.2% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -444.659 ps | -746.404 ps | +301.746 ps | +40.4% | — |
| WC | Setup TNS | Baseline | -289173 ps | -442684 ps | +153511 ps | +34.7% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">138.8 mW</span> | 129.8 mW | +9 mW | -6.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.03 mW</span> | 0.838 mW | +0.192 mW | -22.9% | — |
| WC | Slew violations | Baseline | 0 ps | 2157.12 ps | -2157.12 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0062538 µm</span> | 0.00620839 µm | +4.54092e-05 µm | -0.7% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 57.716 s | 139.465 s | -81.749 s | +58.6% | — |
| 全案 | Flow Runtime | Resizer | 157.581 s | 470.529 s | -312.947 s | +66.5% | — |

## jpeg-scan

**Case 分數：+0.910228**

MCMM 加了 **0.877125 分**，全案項目 加了 **0.033103 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-scan-setup) | <span style="color:#08783f">+0.758931</span> | 77.0% | - |
| [Power](#jpeg-scan-power) | <span style="color:#c62828">-0.015139</span> | 1.5% | 扣分分散在多個 scenario |
| [Hold](#jpeg-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-scan-erc) | <span style="color:#08783f">+0.133333</span> | 13.5% | - |
| [Runtime](#jpeg-scan-runtime) | <span style="color:#08783f">+0.055735</span> | 5.7% | - |
| [Displacement](#jpeg-scan-displacement) | **<span style="color:#c62828">-0.022632</span>** | 2.3% | - |
| [Overflow](#jpeg-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.270837</span> | 30.9% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.291188</span> | 33.2% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.315100</span> | 35.9% |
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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.109882</span> (14.5%) | <span style="color:#08783f">+0.132490</span> (17.5%) | <span style="color:#08783f">+0.242372</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.121194</span> (16.0%) | <span style="color:#08783f">+0.141625</span> (18.7%) | <span style="color:#08783f">+0.262819</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.118707</span> (15.6%) | <span style="color:#08783f">+0.135033</span> (17.8%) | <span style="color:#08783f">+0.253740</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.001569</span> (10.4%) | <span style="color:#c62828">-0.003299</span> (21.8%) | <span style="color:#c62828">-0.004869</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.001587</span> (10.5%) | <span style="color:#c62828">-0.003377</span> (22.3%) | <span style="color:#c62828">-0.004964</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.002034</span> (13.4%) | <span style="color:#c62828">-0.003272</span> (21.6%) | <span style="color:#c62828">-0.005306</span> |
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
| Runtime | <span style="color:#08783f">+0.055735</span> |

### jpeg-scan Displacement

Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Displacement | <span style="color:#c62828">-0.022632</span> |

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
| BC | Setup WNS | Baseline | -211.316 ps | -350.714 ps | +139.398 ps | +39.7% | — |
| BC | Setup TNS | Baseline | -132688 ps | -197937 ps | +65249.3 ps | +33.0% | — |
| BC | Hold WNS | Baseline | 0 ps | -1.53862 ps | +1.53862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | 0 ps | -11.6121 ps | +11.6121 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">337 mW</span> | 308 mW | +29 mW | -9.4% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.118 mW</span> | 0.0985 mW | +0.0195 mW | -19.8% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| TC | Setup WNS | Baseline | -281.515 ps | -489.484 ps | +207.969 ps | +42.5% | — |
| TC | Setup TNS | Baseline | -176334 ps | -277074 ps | +100739 ps | +36.4% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">253 mW</span> | 231 mW | +22 mW | -9.5% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.184 mW</span> | 0.153 mW | +0.031 mW | -20.3% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| WC | Setup WNS | Baseline | -450.393 ps | -757.087 ps | +306.694 ps | +40.5% | — |
| WC | Setup TNS | Baseline | -293630 ps | -456033 ps | +162403 ps | +35.6% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">215.1 mW</span> | 191.7 mW | +23.4 mW | -12.2% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.17 mW</span> | 0.978 mW | +0.192 mW | -19.6% | — |
| WC | Slew violations | Baseline | 0 ps | 2186.71 ps | -2186.71 ps | +100.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 3 | -3 | +100.0% | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -3.39341 ps | -28.4233 ps | +25.0299 ps | +88.1% | +6.60659 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -20.5317 ps | -51937.7 ps | +51917.2 ps | +100.0% | +979.468 ps（門檻 -1000 ps） |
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
| 全案 | 平均位移 | Resizer | <span style="color:#c62828">0.0435435 µm</span> | 0.0299751 µm | +0.0135685 µm | -45.3% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 177.598 s | 376.151 s | -198.553 s | +52.8% | — |
| 全案 | Flow Runtime | Resizer | 351.142 s | 849.92 s | -498.778 s | +58.7% | — |
