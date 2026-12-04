import json
from pathlib import Path
from datetime import timedelta

VERIFIED = frozenset(('signed', 'already_signed'))

class Ledger:
    def __init__(self, path):
        self.path = Path(path)
        self.data = json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else {'blocked':False,'days':{}}
        if type(self.data['blocked']) is not bool or not isinstance(self.data['days'], dict):
            raise ValueError('Invalid ledger')

    def save(self):
        temp = self.path.with_suffix('.tmp')
        temp.write_text(json.dumps(self.data, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
        temp.replace(self.path)

    def record(self, now, status, reason):
        self.data['days'][now.date().isoformat()] = dict(status=status, time=now.isoformat(timespec='seconds'), reason=reason)
        self.save()

    def verified(self, date):
        return self.data['days'].get(date.isoformat(), {}).get('status') in VERIFIED

    def report(self, today):
        days = self.data['days']
        lines = ['# Sign-in report', '', f'{today}: {days.get(today.isoformat(), {}).get("status", "unknown")}', '']
        for month in sorted({date[:7] for date in days}):
            records = [v for k,v in days.items() if k.startswith(month)]
            count = sum(v['status'] in VERIFIED for v in records)
            lines.append(f'- {month}: verified {count}; unresolved {len(records)-count}')
        streak = 0
        while self.verified(today):
            streak += 1
            today -= timedelta(days=1)
        lines.append(f'\nConsecutive locally verified days: {streak}')
        return '\n'.join(lines)+'\n'
