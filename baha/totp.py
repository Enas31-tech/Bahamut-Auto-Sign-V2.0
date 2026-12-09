"""RFC 6238 SHA-1 authenticator codes, using the standard library."""
import base64
import binascii
import hashlib
import hmac
import struct
import time


def decode_seed(seed):
    normalized = ''.join(seed.split()).upper().rstrip('=')
    if not normalized:
        raise ValueError('Invalid TOTP configuration')
    try:
        key = base64.b32decode(normalized + '=' * (-len(normalized) % 8))
    except (ValueError, binascii.Error):
        raise ValueError('Invalid TOTP configuration') from None
    if not key:
        raise ValueError('Invalid TOTP configuration')
    return key


def generate(seed, timestamp=None, digits=6):
    key = decode_seed(seed)
    counter = int(time.time() if timestamp is None else timestamp) // 30
    digest = hmac.new(key, struct.pack('>Q', counter), hashlib.sha1).digest()
    offset = digest[-1] & 15
    number = struct.unpack('>I', digest[offset:offset+4])[0] & 0x7fffffff
    return str(number % (10 ** digits)).zfill(digits)
