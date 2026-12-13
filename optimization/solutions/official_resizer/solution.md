# Official Resizer

## 定義問題情境

只和未優化的 Baseline 比，無法知道自製方法有沒有優於現成工具。這份方案使用主辦方的 OpenROAD Resizer 結果，作為分數、執行時間和平均位移的比較基準。

Setup 與 hold 處理的是資料到達時間的兩側。以下為電路示意，並非實測結果：

```text
[Launch FF/Q] ──較慢的資料路徑──> [Capture FF A/D]  setup：資料太晚到
[Launch FF/Q] ──較快的資料路徑──> [Capture FF B/D]  hold：資料太早到
```

分別看 capture pin 的 setup 與 hold slack；負值表示該檢查有違規。

## 設計對應解法

官方流程保護 clock tree，先估算 placement 寄生並修復電氣規則，再由 Resizer 修 setup 和 hold，最後合法化。Nyuzi、CoralNPU 的 hold buffer 比例上限設為 100%，其餘四案用 OpenROAD 預設值。這份方案只匯入官方結果，不重跑 Resizer。

## 驗證並決定是否保留

主辦方對結果做合法性檢查、global routing 和寄生估算，再取得 MCMM 指標。這份對照採用官方指標及同一套評分設定。匯入參考結果本身不試做候選，因此沒有接受或回滾步驟；此方案不是可提交的 solver。
