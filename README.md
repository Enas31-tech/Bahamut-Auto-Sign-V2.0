<div align="center">

# 巴哈姆特自動簽到
### Bahamut Auto Sign

**每天的簽到，交給雲端。**

![Version](https://img.shields.io/badge/version-v2.1.0--preview-147d80?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Language](https://img.shields.io/badge/語言-繁體中文-64748b?style=flat-square)

[![建立私人專案](https://img.shields.io/badge/開始使用-建立私人專案-16816f?style=for-the-badge&logo=github)](https://github.com/new?template_owner=Enas31-tech&template_name=Bahamut-Auto-Sign-V2.0-Preview&visibility=private)
[![請我喝咖啡](https://img.shields.io/badge/☕_請我喝咖啡-支持開發-f3c78c?style=for-the-badge&labelColor=805442)](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/support/index.html)

[專案網站](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/) · [English](README.en.md) · [部署指南](DEPLOY.md) · [更新紀錄](CHANGELOG.md) · [安全政策](SECURITY.md)

</div>

> **Public Preview**：非官方工具。公開範本及網站須由維護者啟用；本版支援一般登入與 TOTP 兩步驟驗證（TOTP 真實登入尚待驗證）。請先確認服務規範與第三方再散布權利，勿將私人測試庫公開。

## ✨ 功能特色

| 功能 | 說明 |
| :--- | :--- |
| ☁️ 雲端執行 | 不必保持電腦或手機開機 |
| 🕒 三時段防漏簽 | 08:15、14:15、22:15（台灣時間） |
| ✓ 即時驗證 | 查詢簽到狀態，已驗證的當日紀錄跳過後續登入 |
| 🔑 TOTP 驗證 | 選填驗證器原始密鑰，支援六位數時間型驗證碼 |
| 🔒 安全保護 | 安全異常停止重試，人工排除後可解除鎖定 |
| 📊 紀錄報告 | 私人庫保存每日紀錄、月份統計及連續驗證天數 |
| ✉️ 異常通知 | GitHub 原生失敗通知，須自行啟用 Email |

## 🚀 快速開始（全程不必修改程式碼）

### 01｜建立自己的私人專案

點擊上方「建立私人專案」，或於公開來源庫選擇 **Use this template → Create a new repository**。選擇 **Private**，確認建立。不要使用 Fork；不要在公開庫輸入帳密。範本會保留 `.github/workflows` 與其他目錄，不必手動上傳。

### 02｜設定帳號

進入新私人庫的 **Settings → Secrets and variables → Actions → New repository secret**。

| Name | Secret |
| :--- | :--- |
| `USER_ACCOUNT` | 巴哈姆特登入帳號 |
| `USER_PASSWORD` | 巴哈姆特登入密碼 |
| `TOTP_SECRET` | 僅開啟 TOTP 兩步驟驗證者設定：驗證器原始 Base32 密鑰 |

未開啟兩步驟驗證者不需新增第三項。已開啟者請使用官方設定時提供的原始密鑰（不是每 30 秒變動的六位數）。若無法安全取得原始密鑰，請維持人工驗證，不要使用第三方網站解碼或分享驗證 QR。

**安全提醒：** 將帳密和 TOTP 密鑰同存於 GitHub Secrets 會降低雙因素隔離效果。若不接受此風險，請勿使用雲端自動登入；建議人工簽到。不要在公開庫設定 Secrets。

請勿將帳密寫入 README、程式碼、Issues 或日誌。工作流程已明確指定簽到任務 `contents: write`，一般不需放寬全庫預設權限；若組織政策阻擋寫入，請洽管理員。

### 03｜第一次執行

開啟 **Actions → Offline tests** 確認測試通過，再進入 **Bahamut Daily Sign-in → Run workflow → main → Run workflow**。首次不勾選 `reset_block`。若 Actions 被停用，先依 GitHub 提示啟用。已有其他自動簽到程式者，先停用舊版。

### 04｜確認結果

查看 Summary，並到巴哈確認當日簽到狀態。私人庫應新增 `signin-state.json`、`signin-report.md`。翌日確認未簽到情境及排程成功。

## 🕒 每日排程

| 台灣時間（UTC+8） | 任務 |
| :---: | :--- |
| 08:15 | 每日簽到 |
| 14:15 | 補簽檢查 |
| 22:15 | 最後補簽及異常回報 |

GitHub 排程可能延遲；已驗證的當日紀錄會略過後續登入。暫時網路錯誤留待下一時段，不密集重試。帳號安全異常立即回報失敗並停止重試。

## ☕ 支持開發

如果這個工具讓你的每日簽到更輕鬆，歡迎請我喝一杯咖啡，支持後續維護與相容性改善。支持完全自願，不影響任何功能。

[![請我喝咖啡](https://img.shields.io/badge/☕_請我喝咖啡-支持開發-f3c78c?style=for-the-badge&labelColor=805442)](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/support/index.html) · [PayPal 直接支持](https://www.paypal.com/ncp/payment/TGQYT6FMRA7J4)

作者其他專案：[Illustrator 中文工具箱](https://github.com/Enas31-tech/Ladygin-Illustrator-zh-TW)


## 📬 Email 通知

前往 [GitHub 個人通知設定](https://github.com/settings/notifications)，找到 Actions 通知，啟用 Email 與僅失敗通知（若介面提供）。通知由 GitHub 發送，沒有獨立 SMTP，也不使用 Discord 或 LINE。通知送達須視帳號設定及 GitHub 服務而定。

## ❓ 常見問題

<details><summary><b>沒有 Run workflow 按鈕？</b></summary>

確認 Actions 已啟用、工作流程位於預設分支 main，並選擇 Bahamut Daily Sign-in，而非 All workflows。
</details>
<details><summary><b>顯示 already_signed 是錯誤嗎？</b></summary>

不是，代表程式已辨識當日簽到。仍建議首次至巴哈確認。
</details>
<details><summary><b>遇到安全鎖定或驗證碼？</b></summary>

先在巴哈網站人工處理，確認帳密及帳號狀態。排除問題後才手動執行並勾選 reset_block。程式不會繞過驗證；TOTP 錯誤或其他安全驗證要求會停止，不會降級登入。簡訊、Email、推播及硬體金鑰驗證不支援。
</details>
<details><summary><b>可以修改時間嗎？</b></summary>

進階使用者可修改 .github/workflows/actions.yml 的 UTC cron；最後一個時段變更時須同步修改 FINAL_SLOT 比對條件。一般使用者不用修改。
</details>
<details><summary><b>為什麼統計和巴哈不同？</b></summary>

統計只包含本工具已記錄的日期，不是巴哈歷史累計；未執行日期不計入 unresolved。
</details>

## 🛠 開發與維護

```text
.github/workflows/   簽到及離線測試
baha/                API、服務與狀態管理
tests/               離線單元測試
docs/                專案網站與咖啡支持頁
```

本機測試（非一般使用者必須步驟）：

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m unittest discover -s tests -v
```

維護者初次發布、範本及網站設定請見 [DEPLOY.md](DEPLOY.md)。請勿將私人簽到紀錄或 Git 歷史帶入公開來源庫。


## 📌 版本驗收

V2.0 已通過私人庫離線測試、真實帳號已簽到狀態查詢及紀錄提交。跨日自動簽到、補簽、Email 通知與範本安裝仍待實機驗證。V2.1.0 新增 TOTP 離線測試；真實兩步驟登入及跨日排程仍待驗證。

[來源與授權說明](CREDITS.md)
