import os
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from .client import Client
from .state import Ledger
from .service import run

def main():
    parser = argparse.ArgumentParser(description='Bahamut daily sign-in')
    parser.add_argument('--reset-block', action='store_true')
    args = parser.parse_args()
    now = datetime.now(ZoneInfo('Asia/Taipei'))
    manual = os.getenv('GITHUB_EVENT_NAME') in (None, 'workflow_dispatch')
    reset = manual and (args.reset_block or os.getenv('RESET_BLOCK') == 'true')
    final = manual or now.hour >= 22 or os.getenv('FINAL_SLOT') == 'true'
    try:
        ledger = Ledger('signin-state.json')
        status, reason, code = run(ledger, now, lambda: Client(os.getenv('USER_ACCOUNT',''), os.getenv('USER_PASSWORD',''), os.getenv('TOTP_SECRET') or None), reset, final)
        report = ledger.report(now.date())
        Path('signin-report.md').write_text(report, encoding='utf-8')
        summary = f'{now.date()}: {status} — {reason}\n\n{report}'
        print(summary)
        if os.getenv('GITHUB_STEP_SUMMARY'):
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f: f.write(summary)
        return code
    except Exception:
        print('Unexpected local error; inspect configuration and state without exposing credentials.')
        return 1

if __name__ == '__main__': raise SystemExit(main())
