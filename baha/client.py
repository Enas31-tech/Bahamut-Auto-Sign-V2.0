"""Transport adapter for the API contract used by the tested V1 series."""
import secrets
import requests
from .totp import generate

class SafetyStop(Exception): pass
class RetryLater(Exception): pass

class Client:
    def __init__(self, account, password, totp_secret=None):
        self.account, self.password = account, password
        self.totp_secret = totp_secret
        self.http = requests.Session()
        self.headers = {}

    def __enter__(self): return self
    def __exit__(self, *args): self.http.close()

    def request(self, path, fields, headers):
        try:
            response = self.http.post('https://api.gamer.com.tw/' + path, data=fields,
                                      headers=headers, timeout=(5, 20), allow_redirects=False)
        except (requests.ConnectionError, requests.Timeout):
            raise RetryLater('Network unavailable') from None
        except requests.RequestException:
            raise SafetyStop('Transport rejected') from None
        if 500 <= response.status_code < 600:
            raise RetryLater('Server unavailable')
        if response.status_code != 200:
            raise SafetyStop('Unexpected HTTP response; review account manually')
        return response

    def login(self):
        if not self.account or not self.password:
            raise SafetyStop('Missing credentials')
        otp = ''
        if self.totp_secret is not None:
            try:
                otp = generate(self.totp_secret)
            except ValueError:
                raise SafetyStop('Invalid TOTP configuration') from None
        response = self.request('mobile_app/user/v3/do_login.php',
            dict(uid=self.account, passwd=self.password, twoStepAuth=otp, vcode='7045'),
            {'User-Agent':'Bahadroid (https://www.gamer.com.tw/)', 'Cookie':'ckAPP_VCODE=7045'})
        cookie = response.cookies.get('BAHARUNE')
        if not cookie:
            raise SafetyStop('Login rejected or additional verification required')
        token = secrets.token_hex(8)
        self.headers = {'User-Agent':'Mozilla/5.0', 'X-Bahamut-Csrf-Token':token,
                        'Cookie':f'BAHARUNE={cookie}; ckBahamutCsrfToken={token}'}

    def action(self, number):
        response = self.request('user/v1/signin.php', {'action':number}, self.headers)
        try: payload = response.json()
        except ValueError: raise SafetyStop('Unrecognized JSON response') from None
        if not isinstance(payload, dict) or payload.get('error') or not isinstance(payload.get('data'), dict):
            raise SafetyStop('API rejected request or response format changed')
        return payload['data']

    def is_signed(self):
        value = self.action(2).get('signin')
        if type(value) not in (bool, int) or value not in (0, 1):
            raise SafetyStop('Unrecognized sign-in status')
        return bool(value)

    def sign(self): self.action(1)
