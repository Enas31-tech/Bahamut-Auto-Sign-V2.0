import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from unittest.mock import MagicMock
from baha.service import run
from baha.state import Ledger
from baha.client import SafetyStop, RetryLater

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'state.json'
        self.ledger = Ledger(self.path)
        self.now = datetime(2026,12,4,8,15)
        self.factory = MagicMock()
        self.client = self.factory.return_value.__enter__.return_value
    def test_signed(self):
        self.client.is_signed.side_effect = [False,True]
        self.assertEqual(run(self.ledger,self.now,self.factory)[0],'signed')
        self.client.sign.assert_called_once()
        self.assertTrue(Ledger(self.path).verified(self.now.date()))
        self.assertEqual(run(self.ledger,self.now,self.factory)[0],'cached')
        self.factory.assert_called_once()
    def test_already(self):
        self.client.is_signed.return_value = True
        self.assertEqual(run(self.ledger,self.now,self.factory)[0],'already_signed')
        self.client.sign.assert_not_called()
    def test_block(self):
        self.client.login.side_effect = SafetyStop('test')
        self.assertEqual(run(self.ledger,self.now,self.factory)[2],1)
        self.assertTrue(Ledger(self.path).data['blocked'])
        run(self.ledger,self.now,self.factory)
        self.factory.assert_called_once()
    def test_temporary(self):
        self.client.login.side_effect = RetryLater('test')
        self.assertEqual(run(self.ledger,self.now,self.factory)[2],0)
        self.assertEqual(run(self.ledger,self.now,self.factory,final=True)[2],1)
    def test_unverified(self):
        self.client.is_signed.return_value = False
        self.assertEqual(run(self.ledger,self.now,self.factory)[0],'blocked')
    def test_reset(self):
        self.ledger.data['blocked'] = True
        self.client.is_signed.return_value = True
        self.assertEqual(run(self.ledger,self.now,self.factory,reset=True)[0],'already_signed')
