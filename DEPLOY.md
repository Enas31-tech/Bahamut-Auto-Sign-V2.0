# 部署指南 / Deployment

## 維護者：使用 GitHub Desktop 發布乾淨來源庫

確認原始技術來源的再散布授權與服務規範後，才可公開發布。不要公開已有私人紀錄的測試庫。

1. 安裝並登入 [GitHub Desktop](https://desktop.github.com/)（不需要 PowerShell 或部署腳本）。
2. File → New repository，名稱 Bahamut-Auto-Sign-V2.0-Preview，選擇空白位置建立全新本機庫；不要選擇既有私人庫。
3. 解壓本發行 ZIP，把全部內容複製到剛建立的本機庫根目錄，包含 `.github` 與 `.gitignore`。不要覆蓋 `.git`，不要複製私人測試庫的任何資料。
4. 在 Desktop 的 Changes 確認 `.github/workflows/actions.yml`、`.github/workflows/tests.yml` 以及其他來源檔案均存在，且無帳密、私人紀錄或環境檔。Commit to main，然後 Publish repository。僅於授權確認後取消 Keep this code private。
5. 在 GitHub 的 Settings → General 勾選 Template repository。公開來源庫不設定帳密。

## 使用者：從範本建立私人庫

1. 在公開來源庫按 Use this template → Create a new repository，選 Private。全部目錄會被複製，不必手動撰寫或上傳程式碼。
2. Settings → Secrets and variables → Actions，新增 USER_ACCOUNT、USER_PASSWORD。已啟用 TOTP 者另設定 TOTP_SECRET（原始 Base32 密鑰），請先評估兩因素同存於 GitHub 的風險。不要將密碼寫入程式碼或聊天。工作流程已指定 contents: write，不必主動放寬全庫預設權限。
3. 確認 Offline tests 成功，停用舊版簽到，再手動執行 Bahamut Daily Sign-in（不要勾 reset_block，除非已人工排除安全異常）。
4. 確認巴哈實際簽到與紀錄提交。於 GitHub 個人通知設定啟用 Actions 失敗 Email。

English: After rights clearance, create a fresh repository in GitHub Desktop, copy the extracted source tree including dotfiles, review changes, commit and publish. Mark it as a template in Settings → General. Users create a private repository via Use this template and configure USER_ACCOUNT and USER_PASSWORD as Actions secrets. No deployment script or manual code entry is needed. Never publish private history or state. Desktop publishing has not been tested here.

## 專案網站（GitHub Pages）

公開來源庫名稱預設 `Bahamut-Auto-Sign-V2.0-Preview`。在 Settings → Pages 選擇 Deploy from a branch、main、/docs，按 Save。首頁預期為 https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/ ，支持頁為 /support/。如果使用其他庫名，須同步修改 README 及 docs 網站的絕對連結。範本入口須於 Settings → General 勾選 Template repository 後才可使用。首次發布前請核對 PayPal 收款資訊；本版沒有銀行 QR Code。公開庫不得設定巴哈帳密，私人使用者無須啟用 Pages。
