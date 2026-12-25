import unittest
from backend.auth.password_handler import password_hash, verify
from backend.request_handler import respond


class AuthTests(unittest.TestCase):
    def test_password_roundtrip(self):
        stored = password_hash("study example")
        self.assertTrue(verify("study example", stored))
        self.assertFalse(verify("different", stored))

    def test_invalid_request(self):
        self.assertEqual(respond(b"[]", "")[0], 400)
