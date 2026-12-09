# V2.2.0-preview.1 H1

Baseline: 71df0f4981b2ca5ea7a621fa41a8ec068e9f3e66.
Actual baseline lacked TOTP implementation despite README claims. Six baseline tests passed.

Implemented: standard-library SHA-1 TOTP, optional seed configuration, existing twoStepAuth field, Actions secret, regression tests. No new dependency. Existing transport and schedules unchanged. No live account requests were made. Python 3.13.5 offline tests: 13 passed. Python 3.12 CI remains to be run.

Risk: existing unofficial endpoint and field semantics, challenge format, server clock and cookie behavior are not independently verified. Existing app vcode contract is unchanged and may be rejected; do not bypass security checks. Both factors in the same cloud trust domain reduce MFA isolation. Never disclose secrets, raw response or cookies. No fallback on rejected login.

Acceptance: in a private test repository, configure secrets only if acceptable, run Offline tests, then manually run the sign-in workflow once. A cached result is not proof of live login; use a fresh test ledger or a day without a verified record. If blocked, manually inspect account using official site; do not repeatedly reset. Check actual signed status and report. Test next-day scheduled execution separately. Do not publish private state. Release only after service rules and redistribution rights are confirmed.
