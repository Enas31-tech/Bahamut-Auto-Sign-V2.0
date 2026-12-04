# Bahamut Auto Sign V2.0.4 Public Preview

Unofficial Python 3.12 daily check-in utility. Default schedule: 08:15, 14:15 and 22:15 Asia/Taipei. Verified days skip subsequent login attempts. Temporary errors defer to the next scheduled slot; safety errors require manual account review. Accounts requiring additional authentication are not supported.

See [deployment guide](DEPLOY.md) for template-based setup and GitHub Desktop publishing. Create a new **private** repository with main as the default branch, upload the entire tree, and set repository Actions secrets USER_ACCOUNT and USER_PASSWORD. Allow the workflow to commit the state and report files. Run Bahamut Daily Sign-in manually without reset_block. Confirm the actual check-in on Bahamut and inspect the committed report. Enable GitHub Actions failure email notifications in your GitHub account settings. Public repositories skip the sign-in job.

Offline tests: `python -m pip install -r requirements.txt` then `python -m unittest discover -s tests -v`. Local execution with securely provided environment variables: `python -m baha` (no built-in scheduler).

Change UTC cron expressions and the FINAL_SLOT comparison together. GitHub scheduling is best effort. Statistics cover locally recorded days only.

Reference: https://home.gamer.com.tw/artwork.php?sn=6276058 . The architecture is redesigned, but the API adapter retains the previous protocol contract. This is not a clean-room implementation. Source licensing has not been verified; no open-source license is granted here. Verify redistribution rights and service terms before publication. V2.0 passed offline CI, live already-signed status lookup, and record commits in a private test repository. New-day sign-in, fallback slots, email, and GitHub Desktop publishing remain unverified.

## Project website and support

[Project website](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/) · [Support development](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.0-Preview/support/) · [PayPal](https://www.paypal.com/ncp/payment/TGQYT6FMRA7J4). Contributions are voluntary. The website is served from `docs/` via GitHub Pages on the public source repository; private users need not enable Pages. Links require the maintainer to publish and enable the template and Pages first. V2.0.4 changes documentation and presentation only.
