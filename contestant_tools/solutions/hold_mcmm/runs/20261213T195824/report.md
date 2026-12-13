# 跑分報表

Run: 20261213T195824

**六案總分: +4.001791** (6/6)

內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。

**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。

全案項目包含 Runtime、Displacement 和 Overflow。

**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。

## 總覽

總分＝各 case 分數加總（每案權重 1）。

| Case | 分數 | 影響占比 | 最大扣分項 | 主要扣分 scenario | 狀態 |
| --- | --- | --- | --- | --- | --- |
| [aes](#aes) | <span style="color:#08783f">+0.577022</span> | 14.4% | **[Power <span style="color:#c62828">-0.017973</span>](#aes-power)** | 扣分分散在多個 scenario | PASS |
| [aes-scan](#aes-scan) | <span style="color:#08783f">+0.587384</span> | 14.7% | **[Power <span style="color:#c62828">-0.018050</span>](#aes-scan-power)** | 扣分分散在多個 scenario | PASS |
| [jpeg](#jpeg) | <span style="color:#08783f">+0.590140</span> | 14.7% | **[Power <span style="color:#c62828">-0.008723</span>](#jpeg-power)** | 扣分分散在多個 scenario | PASS |
| [jpeg-scan](#jpeg-scan) | <span style="color:#08783f">+0.634381</span> | 15.9% | **[Power <span style="color:#c62828">-0.009047</span>](#jpeg-scan-power)** | 扣分分散在多個 scenario | PASS |
| [nyuzi](#nyuzi) | <span style="color:#08783f">+0.712167</span> | 17.8% | **[ERC <span style="color:#c62828">-0.040464</span>](#nyuzi-erc)** | BC | PASS |
| [coralnpu](#coralnpu) | <span style="color:#08783f">+0.900698</span> | 22.5% | **[Power <span style="color:#c62828">-0.001073</span>](#coralnpu-power)** | 扣分分散在多個 scenario | PASS |

## aes

**Case 分數：+0.577022**

MCMM 加了 **0.447775 分**，全案項目 加了 **0.129246 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-setup) | <span style="color:#08783f">+0.469300</span> | 75.7% | - |
| [Power](#aes-power) | **<span style="color:#c62828">-0.017973</span>** | 2.9% | 扣分分散在多個 scenario |
| [Hold](#aes-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-erc) | <span style="color:#c62828">-0.003552</span> | 0.6% | WC |
| [Runtime](#aes-runtime) | <span style="color:#08783f">+0.079253</span> | 12.8% | - |
| [Displacement](#aes-displacement) | <span style="color:#08783f">+0.049993</span> | 8.1% | - |
| [Overflow](#aes-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.115716</span> | 25.8% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.159605</span> | 35.6% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.172454</span> | 38.5% |

### aes Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.071353</span> (15.2%) | <span style="color:#08783f">+0.050366</span> (10.7%) | <span style="color:#08783f">+0.121719</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.091904</span> (19.6%) | <span style="color:#08783f">+0.073638</span> (15.7%) | <span style="color:#08783f">+0.165542</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.102410</span> (21.8%) | <span style="color:#08783f">+0.079629</span> (17.0%) | <span style="color:#08783f">+0.182039</span> |

### aes Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.001133</span> (6.3%) | <span style="color:#c62828">-0.004870</span> (27.1%) | <span style="color:#c62828">-0.006003</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000985</span> (5.5%) | <span style="color:#c62828">-0.004951</span> (27.5%) | <span style="color:#c62828">-0.005937</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.001322</span> (7.4%) | <span style="color:#c62828">-0.004712</span> (26.2%) | <span style="color:#c62828">-0.006033</span> |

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
| WC | functional | 0.333333 | <span style="color:#c62828">-0.003552</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.003552</span> |

### aes Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.079253</span> |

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
| BC | Setup WNS | Baseline | -168.635 ps | -198.651 ps | +30.0154 ps | +15.1% | — |
| BC | Setup TNS | Baseline | -25426.7 ps | -32352 ps | +6925.27 ps | +21.4% | — |
| BC | Hold WNS | Baseline | -0.60292 ps | -18.5681 ps | +17.9652 ps | +96.8% | +9.39708 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -0.845088 ps | -1379.75 ps | +1378.9 ps | +99.9% | +999.155 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">267 mW</span> | 250 mW | +17 mW | -6.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.0314 mW</span> | 0.0243 mW | +0.0071 mW | -29.2% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -220.414 ps | -282.913 ps | +62.4988 ps | +22.1% | — |
| TC | Setup TNS | Baseline | -32263.1 ps | -44544.6 ps | +12281.5 ps | +27.6% | — |
| TC | Hold WNS | Baseline | -4.67607 ps | -7.73359 ps | +3.05753 ps | +39.5% | +5.32393 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | -192.592 ps | -226.772 ps | +34.1803 ps | +15.1% | +807.408 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">197.1 mW</span> | 186.1 mW | +11 mW | -5.9% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0489 mW</span> | 0.0377 mW | +0.0112 mW | -29.7% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -338.148 ps | -444.28 ps | +106.133 ps | +23.9% | — |
| WC | Setup TNS | Baseline | -45367.2 ps | -65486.7 ps | +20119.6 ps | +30.7% | — |
| WC | Hold WNS | Baseline | -3.19071 ps | -3.85519 ps | +0.664482 ps | +17.2% | +6.80929 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | -59.6418 ps | -68.113 ps | +8.47121 ps | +12.4% | +940.358 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">167.4 mW</span> | 155.1 mW | +12.3 mW | -7.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.304 mW</span> | 0.237 mW | +0.067 mW | -28.3% | — |
| WC | Slew violations | Baseline | <span style="color:#c62828">1731.84 ps</span> | 1565.05 ps | +166.782 ps | -10.7% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.00724798 µm | -0.00724798 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 13.8513 s | 83.357 s | -69.5057 s | +83.4% | — |
| 全案 | Flow Runtime | Resizer | 63.565 s | 255.523 s | -191.958 s | +75.1% | — |

## aes-scan

**Case 分數：+0.587384**

MCMM 加了 **0.458118 分**，全案項目 加了 **0.129266 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#aes-scan-setup) | <span style="color:#08783f">+0.482837</span> | 75.8% | - |
| [Power](#aes-scan-power) | **<span style="color:#c62828">-0.018050</span>** | 2.8% | 扣分分散在多個 scenario |
| [Hold](#aes-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#aes-scan-erc) | <span style="color:#c62828">-0.006669</span> | 1.0% | WC |
| [Runtime](#aes-scan-runtime) | <span style="color:#08783f">+0.079269</span> | 12.4% | - |
| [Displacement](#aes-scan-displacement) | <span style="color:#08783f">+0.049997</span> | 7.9% | - |
| [Overflow](#aes-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### aes-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.104603</span> | 22.8% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.165415</span> | 36.1% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.188099</span> | 41.1% |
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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.063891</span> (13.2%) | <span style="color:#08783f">+0.046679</span> (9.7%) | <span style="color:#08783f">+0.110570</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.086443</span> (17.9%) | <span style="color:#08783f">+0.084939</span> (17.6%) | <span style="color:#08783f">+0.171382</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.100719</span> (20.9%) | <span style="color:#08783f">+0.100166</span> (20.7%) | <span style="color:#08783f">+0.200885</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.001232</span> (6.8%) | <span style="color:#c62828">-0.004734</span> (26.2%) | <span style="color:#c62828">-0.005967</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.001175</span> (6.5%) | <span style="color:#c62828">-0.004792</span> (26.5%) | <span style="color:#c62828">-0.005967</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.001487</span> (8.2%) | <span style="color:#c62828">-0.004630</span> (25.6%) | <span style="color:#c62828">-0.006116</span> |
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
| WC | functional | 0.333333 | <span style="color:#c62828">-0.006669</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.006669</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### aes-scan Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.079269</span> |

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
| BC | Setup WNS | Baseline | -180.325 ps | -209.689 ps | +29.3642 ps | +14.0% | — |
| BC | Setup TNS | Baseline | -29220.1 ps | -36148.8 ps | +6928.73 ps | +19.2% | — |
| BC | Hold WNS | Baseline | -7.10147 ps | -9.5544 ps | +2.45293 ps | +25.7% | +2.89853 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -58.1065 ps | -321.092 ps | +262.985 ps | +81.9% | +941.893 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">305 mW</span> | 284 mW | +21 mW | -7.4% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.033 mW</span> | 0.0257 mW | +0.0073 mW | -28.4% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -232.952 ps | -312.61 ps | +79.6583 ps | +25.5% | — |
| TC | Setup TNS | Baseline | -36941.1 ps | -49875.2 ps | +12934.1 ps | +25.9% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">226.2 mW</span> | 211.3 mW | +14.9 mW | -7.1% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.0515 mW</span> | 0.04 mW | +0.0115 mW | -28.7% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -345.702 ps | -494.211 ps | +148.509 ps | +30.0% | — |
| WC | Setup TNS | Baseline | -50728.2 ps | -72692.9 ps | +21964.7 ps | +30.2% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">191.7 mW</span> | 176 mW | +15.7 mW | -8.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.322 mW</span> | 0.252 mW | +0.07 mW | -27.8% | — |
| WC | Slew violations | Baseline | <span style="color:#c62828">1745.24 ps</span> | 1454.27 ps | +290.97 ps | -20.0% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -1.47109 ps | -42.3246 ps | +40.8535 ps | +96.5% | +8.52891 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -1.47109 ps | -14317.9 ps | +14316.4 ps | +100.0% | +998.529 ps（門檻 -1000 ps） |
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
| WC_test | Slew violations | Baseline | 1745.24 ps | 1454.27 ps | +290.97 ps | -20.0% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0159378 µm | -0.0159378 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 23.9213 s | 151.278 s | -127.357 s | +84.2% | — |
| 全案 | Flow Runtime | Resizer | 83.9008 s | 327.113 s | -243.212 s | +74.4% | — |

## jpeg

**Case 分數：+0.590140**

MCMM 加了 **0.464358 分**，全案項目 加了 **0.125782 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-setup) | <span style="color:#08783f">+0.457259</span> | 75.3% | - |
| [Power](#jpeg-power) | **<span style="color:#c62828">-0.008723</span>** | 1.4% | 扣分分散在多個 scenario |
| [Hold](#jpeg-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-erc) | <span style="color:#08783f">+0.015823</span> | 2.6% | - |
| [Runtime](#jpeg-runtime) | <span style="color:#08783f">+0.075790</span> | 12.5% | - |
| [Displacement](#jpeg-displacement) | <span style="color:#08783f">+0.049992</span> | 8.2% | - |
| [Overflow](#jpeg-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.133551</span> | 28.8% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.155651</span> | 33.5% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.175156</span> | 37.7% |

### jpeg Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.078339</span> (17.1%) | <span style="color:#08783f">+0.057958</span> (12.7%) | <span style="color:#08783f">+0.136296</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.094415</span> (20.6%) | <span style="color:#08783f">+0.064085</span> (14.0%) | <span style="color:#08783f">+0.158500</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.096613</span> (21.1%) | <span style="color:#08783f">+0.065849</span> (14.4%) | <span style="color:#08783f">+0.162462</span> |

### jpeg Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000407</span> (4.7%) | <span style="color:#c62828">-0.002338</span> (26.8%) | <span style="color:#c62828">-0.002745</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000380</span> (4.4%) | <span style="color:#c62828">-0.002469</span> (28.3%) | <span style="color:#c62828">-0.002849</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000603</span> (6.9%) | <span style="color:#c62828">-0.002526</span> (29.0%) | <span style="color:#c62828">-0.003129</span> |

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
| WC | functional | 0.333333 | <span style="color:#08783f">+0.015823</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.015823</span> |

### jpeg Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.075790</span> |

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
| BC | Setup WNS | Baseline | -284.845 ps | -344.796 ps | +59.9505 ps | +17.4% | — |
| BC | Setup TNS | Baseline | -147082 ps | -192268 ps | +45186.2 ps | +23.5% | — |
| BC | Hold WNS | Baseline | -3.63358 ps | -10.2152 ps | +6.58161 ps | +64.4% | +6.36642 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -13.1067 ps | -5162.4 ps | +5149.3 ps | +99.7% | +986.893 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">213.7 mW</span> | 208.6 mW | +5.1 mW | -2.4% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.1 mW</span> | 0.0877 mW | +0.0123 mW | -14.0% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -390.732 ps | -483.732 ps | +93.0002 ps | +19.2% | — |
| TC | Setup TNS | Baseline | -192360 ps | -268377 ps | +76016.6 ps | +28.3% | — |
| TC | Hold WNS | Baseline | 0 ps | -4.63563 ps | +4.63563 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -83.8328 ps | +83.8328 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">161.5 mW</span> | 157.9 mW | +3.6 mW | -2.3% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.155 mW</span> | 0.135 mW | +0.02 mW | -14.8% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -598.955 ps | -746.404 ps | +147.449 ps | +19.8% | — |
| WC | Setup TNS | Baseline | -314376 ps | -442684 ps | +128308 ps | +29.0% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">134.5 mW</span> | 129.8 mW | +4.7 mW | -3.6% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">0.965 mW</span> | 0.838 mW | +0.127 mW | -15.2% | — |
| WC | Slew violations | Baseline | 1133.18 ps | 2157.12 ps | -1023.95 ps | +47.5% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.00620839 µm | -0.00620839 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 29.6891 s | 139.465 s | -109.776 s | +78.7% | — |
| 全案 | Flow Runtime | Resizer | 127.663 s | 470.529 s | -342.866 s | +72.9% | — |

## jpeg-scan

**Case 分數：+0.634381**

MCMM 加了 **0.508382 分**，全案項目 加了 **0.125999 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#jpeg-scan-setup) | <span style="color:#08783f">+0.500991</span> | 76.8% | - |
| [Power](#jpeg-scan-power) | **<span style="color:#c62828">-0.009047</span>** | 1.4% | 扣分分散在多個 scenario |
| [Hold](#jpeg-scan-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#jpeg-scan-erc) | <span style="color:#08783f">+0.016438</span> | 2.5% | - |
| [Runtime](#jpeg-scan-runtime) | <span style="color:#08783f">+0.076000</span> | 11.6% | - |
| [Displacement](#jpeg-scan-displacement) | <span style="color:#08783f">+0.049998</span> | 7.7% | - |
| [Overflow](#jpeg-scan-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### jpeg-scan MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.148425</span> | 29.2% |
| TC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.173199</span> | 34.1% |
| WC | functional | 0.333333 | 0.166667 | <span style="color:#08783f">+0.186758</span> | 36.7% |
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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.075654</span> (15.1%) | <span style="color:#08783f">+0.075698</span> (15.1%) | <span style="color:#08783f">+0.151352</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.092288</span> (18.4%) | <span style="color:#08783f">+0.083883</span> (16.7%) | <span style="color:#08783f">+0.176171</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.095701</span> (19.1%) | <span style="color:#08783f">+0.077767</span> (15.5%) | <span style="color:#08783f">+0.173468</span> |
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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000812</span> (9.0%) | <span style="color:#c62828">-0.002115</span> (23.4%) | <span style="color:#c62828">-0.002927</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000794</span> (8.8%) | <span style="color:#c62828">-0.002179</span> (24.1%) | <span style="color:#c62828">-0.002972</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.001069</span> (11.8%) | <span style="color:#c62828">-0.002079</span> (23.0%) | <span style="color:#c62828">-0.003148</span> |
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
| BC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| TC | functional | 0.333333 | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.016438</span> (100.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.016438</span> |
| BC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| TC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |
| WC_test | scan test | 0.000000 | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000（不計分）</span> | <span style="color:#6b7280">+0.000000</span> |

### jpeg-scan Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.076000</span> |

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
| BC | Setup WNS | Baseline | -271.069 ps | -350.714 ps | +79.6448 ps | +22.7% | — |
| BC | Setup TNS | Baseline | -153013 ps | -197937 ps | +44924.2 ps | +22.7% | — |
| BC | Hold WNS | Baseline | -1.08751 ps | -1.53862 ps | +0.451111 ps | +29.3% | +8.91249 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -1.08751 ps | -11.6121 ps | +10.5246 ps | +90.6% | +998.912 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">323 mW</span> | 308 mW | +15 mW | -4.9% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">0.111 mW</span> | 0.0985 mW | +0.0125 mW | -12.7% | — |
| BC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| TC | Setup WNS | Baseline | -366.307 ps | -489.484 ps | +123.177 ps | +25.2% | — |
| TC | Setup TNS | Baseline | -200362 ps | -277074 ps | +76712 ps | +27.7% | — |
| TC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">242 mW</span> | 231 mW | +11 mW | -4.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">0.173 mW</span> | 0.153 mW | +0.02 mW | -13.1% | — |
| TC | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| WC | Setup WNS | Baseline | -580.458 ps | -757.087 ps | +176.629 ps | +23.3% | — |
| WC | Setup TNS | Baseline | -325104 ps | -456033 ps | +130929 ps | +28.7% | — |
| WC | Hold WNS | Baseline | 0 ps | 0 ps | +0 ps | — | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | 0 ps | +0 ps | — | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">204 mW</span> | 191.7 mW | +12.3 mW | -6.4% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">1.1 mW</span> | 0.978 mW | +0.122 mW | -12.5% | — |
| WC | Slew violations | Baseline | 1108.35 ps | 2186.71 ps | -1078.36 ps | +49.3% | — |
| WC | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| BC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Hold WNS | Baseline | -1.09843 ps | -28.4233 ps | +27.3249 ps | +96.1% | +8.90157 ps（門檻 -10 ps） |
| BC_test | Hold TNS | Baseline | -4.13623 ps | -51937.7 ps | +51933.6 ps | +100.0% | +995.864 ps（門檻 -1000 ps） |
| BC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| BC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| BC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| TC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Hold WNS | Baseline | 0 ps | -23.1858 ps | +23.1858 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC_test | Hold TNS | Baseline | 0 ps | -24357.8 ps | +24357.8 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC_test | Slew violations | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| TC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| TC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| WC_test | Setup WNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Setup TNS | Baseline | 0 ps | 0 ps | +0 ps | — | — |
| WC_test | Hold WNS | Baseline | 0 ps | -13.499 ps | +13.499 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC_test | Hold TNS | Baseline | 0 ps | -874.924 ps | +874.924 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC_test | Slew violations | Baseline | 1108.35 ps | 2186.71 ps | -1078.36 ps | +49.3% | — |
| WC_test | Capacitance violations | Baseline | 0 fF | 0 fF | +0 fF | — | — |
| WC_test | Fanout violations | Baseline | 3 | 3 | +0 | -0.0% | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0299751 µm | -0.0299751 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 76.2107 s | 376.151 s | -299.94 s | +79.7% | — |
| 全案 | Flow Runtime | Resizer | 235.758 s | 849.92 s | -614.162 s | +72.3% | — |

## nyuzi

**Case 分數：+0.712167**

MCMM 加了 **0.576426 分**，全案項目 加了 **0.135741 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#nyuzi-setup) | <span style="color:#08783f">+0.618141</span> | 77.7% | - |
| [Power](#nyuzi-power) | <span style="color:#c62828">-0.001251</span> | 0.2% | 扣分分散在多個 scenario |
| [Hold](#nyuzi-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#nyuzi-erc) | **<span style="color:#c62828">-0.040464</span>** | 5.1% | BC |
| [Runtime](#nyuzi-runtime) | <span style="color:#08783f">+0.085743</span> | 10.8% | - |
| [Displacement](#nyuzi-displacement) | <span style="color:#08783f">+0.049998</span> | 6.3% | - |
| [Overflow](#nyuzi-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### nyuzi MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.124665</span> | 21.6% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.203511</span> | 35.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.248250</span> | 43.1% |

### nyuzi Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.107917</span> (17.5%) | <span style="color:#08783f">+0.049304</span> (8.0%) | <span style="color:#08783f">+0.157221</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.152582</span> (24.7%) | <span style="color:#08783f">+0.062837</span> (10.2%) | <span style="color:#08783f">+0.215419</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.171440</span> (27.7%) | <span style="color:#08783f">+0.074060</span> (12.0%) | <span style="color:#08783f">+0.245500</span> |

### nyuzi Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000306</span> (24.5%) | <span style="color:#c62828">-0.000063</span> (5.0%) | <span style="color:#c62828">-0.000369</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000248</span> (19.9%) | <span style="color:#c62828">-0.000099</span> (7.9%) | <span style="color:#c62828">-0.000347</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000216</span> (17.3%) | <span style="color:#c62828">-0.000318</span> (25.5%) | <span style="color:#c62828">-0.000535</span> |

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
| BC | functional | 0.333333 | <span style="color:#c62828">-0.010547</span> (22.4%) | <span style="color:#c62828">-0.021640</span> (46.0%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.032187</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.003869</span> (8.2%) | <span style="color:#c62828">-0.007692</span> (16.4%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.011561</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.002959</span> (6.3%) | <span style="color:#08783f">+0.000325</span> (0.7%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.003284</span> |

### nyuzi Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.085743</span> |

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
| BC | Setup WNS | Baseline | -465.401 ps | -546.189 ps | +80.7874 ps | +14.8% | — |
| BC | Setup TNS | Baseline | -1.21669e+06 ps | -1.79918e+06 ps | +582490 ps | +32.4% | — |
| BC | Hold WNS | Baseline | -7.36905 ps | -49.0764 ps | +41.7073 ps | +85.0% | +2.63095 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -29.6267 ps | -444158 ps | +444128 ps | +100.0% | +970.373 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">759.3 mW</span> | 745.6 mW | +13.7 mW | -1.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">8 mW</span> | 7.97 mW | +0.03 mW | -0.4% | — |
| BC | Slew violations | Baseline | <span style="color:#c62828">1042.26 ps</span> | 791.74 ps | +250.515 ps | -31.6% | — |
| BC | Capacitance violations | Baseline | <span style="color:#c62828">4.50385 fF</span> | 2.73091 fF | +1.77293 fF | -64.9% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -664.239 ps | -818.545 ps | +154.306 ps | +18.9% | — |
| TC | Setup TNS | Baseline | -1.40788e+06 ps | -2.59635e+06 ps | +1.18847e+06 ps | +45.8% | — |
| TC | Hold WNS | Baseline | 0 ps | -45.1238 ps | +45.1238 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -245065 ps | +245065 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">680.9 mW</span> | 670.9 mW | +10 mW | -1.5% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">8.5 mW</span> | 8.45 mW | +0.05 mW | -0.6% | — |
| TC | Slew violations | Baseline | <span style="color:#c62828">3582.82 ps</span> | 3210.19 ps | +372.623 ps | -11.6% | — |
| TC | Capacitance violations | Baseline | <span style="color:#c62828">8.5902 fF</span> | 6.97963 fF | +1.61057 fF | -23.1% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -1004.46 ps | -1291.39 ps | +286.92 ps | +22.2% | — |
| WC | Setup TNS | Baseline | -2.05364e+06 ps | -4.22838e+06 ps | +2.17474e+06 ps | +51.4% | — |
| WC | Hold WNS | Baseline | 0 ps | -34.2862 ps | +34.2862 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -47053.6 ps | +47053.6 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">664.1 mW</span> | 655.6 mW | +8.5 mW | -1.3% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">16 mW</span> | 15.7 mW | +0.3 mW | -1.9% | — |
| WC | Slew violations | Baseline | 452586 ps | 496676 ps | -44090.6 ps | +8.9% | — |
| WC | Capacitance violations | Baseline | 47.5091 fF | 47.9769 fF | -0.467805 fF | +1.0% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0242577 µm | -0.0242577 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 351.554 s | 2717.59 s | -2366.04 s | +87.1% | — |
| 全案 | Flow Runtime | Resizer | 1085.11 s | 6965.89 s | -5880.79 s | +84.4% | — |

## coralnpu

**Case 分數：+0.900698**

MCMM 加了 **0.765350 分**，全案項目 加了 **0.135347 分**。

Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。

| Component | 加權貢獻 | 影響占比 | 主要扣分 scenario |
| --- | --- | --- | --- |
| [Setup](#coralnpu-setup) | <span style="color:#08783f">+0.755627</span> | 83.7% | - |
| [Power](#coralnpu-power) | **<span style="color:#c62828">-0.001073</span>** | 0.1% | 扣分分散在多個 scenario |
| [Hold](#coralnpu-hold) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |
| [ERC](#coralnpu-erc) | <span style="color:#08783f">+0.010796</span> | 1.2% | - |
| [Runtime](#coralnpu-runtime) | <span style="color:#08783f">+0.085349</span> | 9.5% | - |
| [Displacement](#coralnpu-displacement) | <span style="color:#08783f">+0.049999</span> | 5.5% | - |
| [Overflow](#coralnpu-overflow) | <span style="color:#6b7280">+0.000000</span> | 0.0% | - |

### coralnpu MCMM

每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。

| Scenario | Mode | Setup / Power / ERC weight | Hold weight | 總貢獻 | 影響占比 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.174235</span> | 22.8% |
| TC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.254990</span> | 33.3% |
| WC | functional | 0.333333 | 0.333333 | <span style="color:#08783f">+0.336125</span> | 43.9% |

### coralnpu Setup

Metric 權重：TNS 1, WNS 1.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝TNS ＋ WNS。
正規化計分值＝（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | TNS | WNS | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#08783f">+0.077122</span> (10.2%) | <span style="color:#08783f">+0.090044</span> (11.9%) | <span style="color:#08783f">+0.167166</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.122480</span> (16.2%) | <span style="color:#08783f">+0.128075</span> (16.9%) | <span style="color:#08783f">+0.250555</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.173905</span> (23.0%) | <span style="color:#08783f">+0.164000</span> (21.7%) | <span style="color:#08783f">+0.337906</span> |

### coralnpu Power

Metric 權重：Dynamic 0.05, Leakage 0.05.

各 metric 欄＝Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝Dynamic ＋ Leakage。
正規化計分值＝（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分。

各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。

| Scenario | Mode | Scenario 權重 | Dynamic | Leakage | 本列合計 |
| --- | --- | --- | --- | --- | --- |
| BC | functional | 0.333333 | <span style="color:#c62828">-0.000126</span> (11.7%) | <span style="color:#c62828">-0.000230</span> (21.4%) | <span style="color:#c62828">-0.000355</span> |
| TC | functional | 0.333333 | <span style="color:#c62828">-0.000130</span> (12.1%) | <span style="color:#c62828">-0.000188</span> (17.5%) | <span style="color:#c62828">-0.000318</span> |
| WC | functional | 0.333333 | <span style="color:#c62828">-0.000157</span> (14.6%) | <span style="color:#c62828">-0.000242</span> (22.6%) | <span style="color:#c62828">-0.000399</span> |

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
| BC | functional | 0.333333 | <span style="color:#08783f">+0.010023</span> (36.6%) | <span style="color:#c62828">-0.002599</span> (9.5%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.007425</span> |
| TC | functional | 0.333333 | <span style="color:#08783f">+0.007645</span> (27.9%) | <span style="color:#c62828">-0.002891</span> (10.5%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#08783f">+0.004754</span> |
| WC | functional | 0.333333 | <span style="color:#08783f">+0.001432</span> (5.2%) | <span style="color:#c62828">-0.002814</span> (10.3%) | <span style="color:#6b7280">+0.000000</span> (0.0%) | <span style="color:#c62828">-0.001382</span> |

### coralnpu Runtime

Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。

| 全案項目（只計一次） | 加權貢獻 |
| --- | --- |
| Runtime | <span style="color:#08783f">+0.085349</span> |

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
| BC | Setup WNS | Baseline | -907.958 ps | -1244 ps | +336.046 ps | +27.0% | — |
| BC | Setup TNS | Baseline | -8.57842e+06 ps | -1.11606e+07 ps | +2.58218e+06 ps | +23.1% | — |
| BC | Hold WNS | Baseline | -4.15809 ps | -34.3035 ps | +30.1454 ps | +87.9% | +5.84191 ps（門檻 -10 ps） |
| BC | Hold TNS | Baseline | -10.6955 ps | -814101 ps | +814091 ps | +100.0% | +989.304 ps（門檻 -1000 ps） |
| BC | Dynamic Power | Baseline | <span style="color:#c62828">1204 mW</span> | 1195 mW | +9 mW | -0.8% | — |
| BC | Leakage Power | Baseline | <span style="color:#c62828">2.94 mW</span> | 2.9 mW | +0.04 mW | -1.4% | — |
| BC | Slew violations | Baseline | 47249.6 ps | 67566.9 ps | -20317.2 ps | +30.1% | — |
| BC | Capacitance violations | Baseline | <span style="color:#c62828">258.746 fF</span> | 240.033 fF | +18.713 fF | -7.8% | — |
| BC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| TC | Setup WNS | Baseline | -1041.45 ps | -1691.29 ps | +649.837 ps | +38.4% | — |
| TC | Setup TNS | Baseline | -7.98837e+06 ps | -1.26286e+07 ps | +4.64025e+06 ps | +36.7% | — |
| TC | Hold WNS | Baseline | 0 ps | -25.0251 ps | +25.0251 ps | +100.0% | +10 ps（門檻 -10 ps） |
| TC | Hold TNS | Baseline | 0 ps | -304434 ps | +304434 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| TC | Dynamic Power | Baseline | <span style="color:#c62828">904 mW</span> | 897 mW | +7 mW | -0.8% | — |
| TC | Leakage Power | Baseline | <span style="color:#c62828">4.48 mW</span> | 4.43 mW | +0.05 mW | -1.1% | — |
| TC | Slew violations | Baseline | 75459 ps | 97914.2 ps | -22455.2 ps | +22.9% | — |
| TC | Capacitance violations | Baseline | <span style="color:#c62828">226.588 fF</span> | 208.505 fF | +18.0834 fF | -8.7% | — |
| TC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| WC | Setup WNS | Baseline | -1301.95 ps | -2562.89 ps | +1260.94 ps | +49.2% | — |
| WC | Setup TNS | Baseline | -7.23793e+06 ps | -1.51331e+07 ps | +7.8952e+06 ps | +52.2% | — |
| WC | Hold WNS | Baseline | 0 ps | -12.4531 ps | +12.4531 ps | +100.0% | +10 ps（門檻 -10 ps） |
| WC | Hold TNS | Baseline | 0 ps | -452.07 ps | +452.07 ps | +100.0% | +1000 ps（門檻 -1000 ps） |
| WC | Dynamic Power | Baseline | <span style="color:#c62828">752 mW</span> | 745 mW | +7 mW | -0.9% | — |
| WC | Leakage Power | Baseline | <span style="color:#c62828">27.9 mW</span> | 27.5 mW | +0.4 mW | -1.5% | — |
| WC | Slew violations | Baseline | 996915 ps | 1.04168e+06 ps | -44763.7 ps | +4.3% | — |
| WC | Capacitance violations | Baseline | <span style="color:#c62828">220.117 fF</span> | 202.98 fF | +17.1374 fF | -8.4% | — |
| WC | Fanout violations | Baseline | 0 | 0 | +0 | — | — |
| 全案 | 平均位移 | Resizer | 0 µm | 0.0416606 µm | -0.0416606 µm | +100.0% | — |
| 全案 | 最大 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | 總 Overflow | 門檻 | 0 | 0 | +0 | — | — |
| 全案 | Tool Runtime | Resizer | 2863.53 s | 21830.6 s | -18967.1 s | +86.9% | — |
| 全案 | Flow Runtime | Resizer | 6687.17 s | 41314.7 s | -34627.6 s | +83.8% | — |
