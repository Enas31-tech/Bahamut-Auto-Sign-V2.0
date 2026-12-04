# Bahamut Auto Sign V2.0.2 Public Preview

非官方巴哈姆特每日簽到工具。使用 Python 3.12 與 GitHub Actions，預設台灣時間 08:15、14:15、22:15。已驗證的每日紀錄會跳過後續登入；遇到帳號安全異常停止，暫時網路錯誤留待下一時段。此版僅支援未啟用兩步驟驗證的帳號，不會繞過額外驗證。

## 快速部署

公開範本建立後，使用 **Use this template → Create a new repository → Private**，無須手動建立任何程式碼。維護者可使用 GitHub Desktop 一次提交完整 ZIP 解壓後的檔案（包含 `.github`），無須部署腳本。詳細見 [部署指南](DEPLOY.md)。

## 安裝（手動備用方式）

1. 建立全新的私人 GitHub repository，預設分支 main。不要直接 fork 成公開執行專案。
2. 解壓縮並上傳全部原始碼，保留 `baha/`、`tests/`、`.github/workflows/` 的路徑。
3. Settings → Secrets and variables → Actions，新增 `USER_ACCOUNT`、`USER_PASSWORD`。不要將密碼寫入檔案。
4. 確認 Actions 可以寫入私人 repository 的 main 分支，以保存 `signin-state.json` 和 `signin-report.md`。
5. Actions → Bahamut Daily Sign-in → Run workflow。首次不要勾選 reset_block。
6. 確認 Summary 與巴哈實際簽到狀態，再檢查紀錄檔是否提交。明天檢查未簽到情境。
7. 在 https://github.com/settings/notifications 啟用 Actions 的失敗 Email 通知。通知由 GitHub 發送，並非獨立寄信服務。

## Windows 本機測試

PowerShell（在解壓縮目錄）：

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m unittest discover -s tests -v
```

若需本機實際簽到，使用安全的環境變數輸入方式設定 USER_ACCOUNT 與 USER_PASSWORD，再執行 `py -3.12 -m baha`。本機執行不自帶排程；不要同時在不同環境登入。執行後清除環境變數。

## 排程與異常

修改 `.github/workflows/actions.yml` 的 cron（UTC），最後一個時段若修改，須同步修改 `FINAL_SLOT` 比對條件。網路暫時異常不立即重試登入，最後時段失敗才回報失敗；安全異常立即失敗，需人工排除後手動勾選 reset_block。GitHub 排程可能延遲。統計僅涵蓋本程式記錄的日期，不是巴哈歷史天數；未執行的日期不計入 unresolved。公開 repository 的簽到 job 會跳過，離線測試仍可執行。

## 參考與權利

技術參考：https://home.gamer.com.tw/artwork.php?sn=6276058 。V2 重新設計服務、紀錄與 CLI，但 API adapter 延續 V1 的協定資訊，非 clean-room 實作。原文授權未核實，暫未提供開源授權，公開再散布前須確認相關權利與巴哈服務規範。非官方產品。

## 驗收狀態

V2.0 已在私人 GitHub 專案通過離線測試、真實帳號已簽到狀態查詢與紀錄提交。V2.0.2 保留核心程式；跨日簽到、補簽、Email 和GitHub Desktop 發布流程實機測試仍待驗證。公開前仍須確認授權。

English: [README.en.md](README.en.md)
