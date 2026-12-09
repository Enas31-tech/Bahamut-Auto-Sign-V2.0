import unittest
import base64
from unittest.mock import patch, MagicMock
from baha.totp import generate
from baha.client import Client, SafetyStop

SEED = base64.b32encode(b'12345678901234567890').decode()

class TotpTests(unittest.TestCase):
    def test_rfc6238(self):
        for stamp, expected in [(59,'94287082'),(1111111109,'07081804'),(1111111111,'14050471'),(1234567890,'89005924'),(2000000000,'69279037'),(20000000000,'65353130')]:
            with self.subTest(stamp=stamp):
                self.assertEqual(generate(SEED, stamp, 8), expected)
                self.assertEqual(generate(SEED, stamp), expected[-6:])
    def test_normalization(self):
        self.assertEqual(generate(SEED.lower(),59), '287082')
    def test_invalid(self):
        for seed in ('','!!!','A'):
            with self.assertRaises(ValueError): generate(seed,59)
    @patch('baha.client.generate', return_value='012345')
    def test_login_field(self, gen):
        with Client('test','dummy',SEED) as client:
            client.request = MagicMock()
            client.request.return_value.cookies.get.return_value = 'dummy-cookie'
            client.login()
            self.assertEqual(client.request.call_args.args[1]['twoStepAuth'],'012345')
            gen.assert_called_once_with(SEED)
    def test_regular_login(self):
        with Client('test','dummy') as client:
            client.request = MagicMock()
            client.request.return_value.cookies.get.return_value = 'dummy-cookie'
            client.login()
            self.assertEqual(client.request.call_args.args[1]['twoStepAuth'],'')
    def test_rejected(self):
        with Client('test','dummy',SEED) as client:
            client.request = MagicMock()
            client.request.return_value.cookies.get.return_value = None
            with self.assertRaises(SafetyStop): client.login()
            client.request.assert_called_once()
    def test_invalid_seed_stops_before_network(self):
        with Client('test','dummy','!!!') as client:
            client.request = MagicMock()
            with self.assertRaises(SafetyStop): client.login()
            client.request.assert_not_called()
