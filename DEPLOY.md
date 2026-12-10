# 部署指南 / Deployment

## 維護者：升級既有公開來源庫

維持原專案 `Bahamut-Auto-Sign-V2.2`，不另建公開庫。公開庫僅發布來源及離線測試；私人庫才執行簽到。確認再散布權利、服務規範及驗收條件後再正式發布。

1. 從既有 main 建立文件更新分支，只提交本次核准的文件差異。
2. 檢查 Offline tests、檔案差異及歷史敏感資料；通過後合併。
3. 保留公開庫的私人執行限制，不將私人簽到紀錄或 Git 歷史帶入公開庫。
4. 確認 Settings → General 的 Template repository 設定及 Pages 的 main /docs 設定。

## 使用者：從範本建立私人庫

1. 在公開來源庫按 Use this template → Create a new repository，選 Private。全部目錄會被複製，不必手動撰寫或上傳程式碼。
2. Settings → Secrets and variables → Actions，新增 USER_ACCOUNT、USER_PASSWORD。已啟用 TOTP 者另設定 TOTP_SECRET（原始 Base32 密鑰），請先評估兩因素同存於 GitHub 的風險。不要將密碼寫入程式碼或聊天。工作流程已指定 contents: write，不必主動放寬全庫預設權限。
3. 確認 Offline tests 成功，停用舊版簽到，再手動執行 Bahamut Daily Sign-in（不要勾 reset_block，除非已人工排除安全異常）。
4. 確認巴哈實際簽到與紀錄提交。於 GitHub 個人通知設定啟用 Actions 失敗 Email。

English: After rights clearance, update the existing public source repository through a reviewed branch. Keep the private-only execution guard. Mark the public source repository as a template in Settings → General. Users create a private repository via Use this template and configure USER_ACCOUNT and USER_PASSWORD as Actions secrets. TOTP is optional; see the security policy before deciding whether to store a second factor in the same trust domain. No deployment script or manual code entry is needed. Never publish private history or state. Desktop publishing has not been tested here.

## 專案網站（GitHub Pages）

公開來源庫名稱預設 `Bahamut-Auto-Sign-V2.2`。在 Settings → Pages 選擇 Deploy from a branch、main、/docs，按 Save。首頁預期為 https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/ ，支持頁為 /support/。如果使用其他庫名，須同步修改 README 及 docs 網站的絕對連結。範本入口須於 Settings → General 勾選 Template repository 後才可使用。首次發布前請核對 PayPal 收款資訊；付款頁及外部圖片的實際內容、收款資訊與授權尚待維護者核對。公開庫不得設定巴哈帳密，私人使用者無須啟用 Pages。
