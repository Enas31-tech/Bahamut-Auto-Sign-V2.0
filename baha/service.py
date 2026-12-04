from .client import SafetyStop, RetryLater

def run(ledger, now, client_factory, reset=False, final=False):
    if reset:
        ledger.data['blocked'] = False
        ledger.save()
    if ledger.data['blocked']:
        # Never overwrite an earlier verified day with a later failure.
        return 'blocked', 'Manual account review required', 1
    if ledger.verified(now.date()):
        return 'cached', 'Already verified today; no login', 0
    try:
        with client_factory() as client:
            client.login()
            if client.is_signed():
                status = 'already_signed'
            else:
                client.sign()
                if not client.is_signed():
                    raise SafetyStop('Sign-in not verified')
                status = 'signed'
        reason, code = 'Live status verified', 0
    except RetryLater as exc:
        status, reason, code = 'temporary', str(exc), int(final)
    except SafetyStop as exc:
        ledger.data['blocked'] = True
        status, reason, code = 'blocked', str(exc), 1
    ledger.record(now, status, reason)
    return status, reason, code
