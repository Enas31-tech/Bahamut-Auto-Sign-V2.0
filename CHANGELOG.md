# V2.2.0-rc.1 — release preparation

- Documentation-only review based on public main commit 735f80a.
- Both login modes reported successful by the maintainer; 13 offline tests passed in GitHub Actions and local review.
- Retain private-only execution, existing schedules and unchanged Python core.
- Correct repository links and deployment guidance.
- Release blocked pending rights/service compliance, security review of repository history and independent scheduled-run evidence.

# V2.2.0-preview.1

- Implement optional RFC 6238 SHA-1 TOTP, 30-second period, six digits.
- Pass code in existing twoStepAuth field; wire optional Actions secret.
- 13 offline tests passed; live API acceptance not verified.

# V2.0.4 Public Preview

- 修正公開儲存庫、GitHub Pages 與範本連結。
- README 支持開發區塊移至 Email 通知上方。
- 簽到核心與工作流程不變。

# V2.0.3 Public Preview

- 重整 README、快速安裝與 FAQ。
- 新增 GitHub Pages 專案首頁及專屬咖啡支持頁。
- 沿用既有 PayPal 連結；不含未取得的銀行 QR Code。
- 核心程式與工作流程不變。

# Changelog

## 2.0.2-public-preview
- Removed PowerShell deployment script; documented GitHub Desktop and template-only setup.
- Core and workflows unchanged.

## 2.0.1-public-preview
- Template-based setup and Windows deployment script with source allowlist.
- Private main-only sign-in job; job-scoped write access.
- Updated verification status and deployment documentation.
- Redistribution rights and remaining live tests pending.

## 2.0.0-preview
- Modular transport, service, state and CLI.
- Offline tests and CI, bilingual documentation.
- Atomic ledger updates and same-day cache.
- Private-repository execution guard, three daily slots, safety lock.
- Live validation and redistribution rights pending.
