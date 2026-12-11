# Resizer：放寬 hold 迭代門檻

問題：Nyuzi 的 hold 違規是因為第一批掃完就被迭代門檻擋下，還是多掃幾批也難以在保護 setup 的情況下修掉？

輸入：同一份 post-CTS 設計、官方 MCMM 約束、library 與 RC 設定。
→ 沿用純 Resizer A 組的設計修復、setup 策略與迭代設定。
→ Hold 取消 max_iterations 檢查，並把無停用選項的 max_passes 設成 2,000,000,000，使其在本實驗中不構成實際限制。
→ 保留原本的 setup 保護、buffer/面積限制和評測時間限制。
→ 合法化後由同一 evaluator 做 global routing、合法性及 MCMM 跑分。

輸出：比較 BC Hold TNS、違規端點數、setup、時間和總分。此 Resizer flow 僅作研究對照，不可提交競賽。
