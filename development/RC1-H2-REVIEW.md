# RC.1 H2 發布前審查 / 2026-12-10

## 基準及範圍
- GitHub main ZIP commit 735f80a24d0d82b8b25454ca67994053b299bfc8。
- 只修改文件、網站版本及連結；不修改 Python 核心、測試、排程、依賴或 workflow。
- 本機 Python 3.13.5 / requests 2.32.5 / tzdata 2026.2：13/13 離線測試通過。先前使用者提供 GitHub Actions #71 亦顯示 13/13 通過。
- 兩種帳號登入及 12/10 簽到成功由使用者回報，尚無私人庫跨日排程詳細證據。

## 審查結果
- 公開庫 signin job 被 private/main 條件跳過屬預期；保留該限制。公開庫若曾設定登入 secrets，應移除；私人庫保留正常運作，不要求關閉 MFA。
- workflow 頂層 contents: read，簽到 job 為了寫入私人紀錄提升為 contents: write；離線測試不持久保存 checkout 憑證。未變更權限。
- 目前快照不含 signin-state.json、signin-report.md 或 .env。針對文字檔執行 GitHub token、AWS access key、PEM 私鑰、直接環境憑證賦值的有限模式掃描，未命中；測試種子和 dummy 值不代表真實憑證。這不是完整秘密掃描；未解析內嵌圖片或遠端資產，未檢查 Git 歷史或執行日誌。
- README、部署文件、網站原有 Preview 庫名連結與版本不一致，本次修正為既有正式庫名及 RC.1；網站未做瀏覽器預覽或遠端連結驗證。

## 尚未結案的風險及發布門檻
1. CREDITS.md 明載原始技術再散布權利未核實，且沒有開源授權。需由維護者確認權利及服務規範；未確認不得宣告正式發布。
2. 既有非官方登入 adapter 含固定驗證相關欄位。其安全語意及服務端授權未核實；不得聲稱沒有繞過任何安全機制或已獲官方支援。若不能確認合規，應停止自動登入並改用官方人工操作。
3. GitHub Actions 標籤與未完全鎖定套件有供應鏈風險；尚無完整相依漏洞及歷史掃描。兩因素同存存在隔離風險。
4. 私人庫 scheduled run 須實際顯示新日期的 signed/live status verified，並核對官方簽到結果；cached、already_signed 不等於證明本工具完成新日簽到。補簽與通知等仍待驗證。
5. 公開網站付款資產、外部連結及授權待核實；文件變更先走 PR，勿直接覆蓋 main。正式 Release 暫緩。

## 下一步
維護者先確認來源授權與服務規範、檢查公開庫歷史和 secrets，提供私人庫去敏排程證據。核實後才評估是否發布。此 H2 是審查候選包，不是已核准正式版本。
