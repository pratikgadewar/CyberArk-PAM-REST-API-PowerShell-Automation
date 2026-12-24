"""Integration tests for the actual local mock API over HTTP (stdlib only)."""
import json
from pathlib import Path
import sys
import threading
import unittest
import urllib.error
import urllib.request
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mock-api"))
from server import make_server

class MockApiTests(unittest.TestCase):
    def setUp(self):
        self.server = make_server(0)
        self.worker = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.worker.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.worker.join()

    def request(self, path, payload=None):
        data = None if payload is None else json.dumps(payload).encode()
        req = urllib.request.Request(self.base + path, data=data, headers={"Content-Type":"application/json"})
        try:
            with urllib.request.urlopen(req, timeout=3) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as r:
            return r.code, json.load(r)

    def safe(self, **changes):
        return {"name":"DEMO-TEST","owner":"DemoOps","approval":"APPROVED"} | changes

    def account(self, **changes):
        return {"accountName":"demo-test","target":"test.example.invalid","safe":"DEMO-TEST",
                "platform":"Linux","approval":"APPROVED"} | changes

    def test_health_and_seed(self):
        self.assertEqual(self.request("/health")[1]["environment"],"fictional-local-demo")
        self.assertEqual(self.request("/demo/accounts")[1]["count"],1)

    def test_safe_create_and_idempotence(self):
        self.assertEqual(self.request("/demo/safes", self.safe())[0],201)
        self.assertEqual(self.request("/demo/safes", self.safe())[1]["status"],"unchanged")
        self.assertEqual(self.request("/demo/safes", self.safe(owner="DemoOther"))[0],409)

    def test_pending_approval(self):
        self.assertEqual(self.request("/demo/safes", self.safe(approval="PENDING"))[0],403)
        self.assertEqual(self.request("/demo/accounts", self.account(approval="PENDING"))[0],403)

    def test_missing_safe_rejected(self):
        self.assertEqual(self.request("/demo/accounts", self.account())[0],409)

    def test_account_create_and_conflict(self):
        self.request("/demo/safes",self.safe())
        self.assertEqual(self.request("/demo/accounts",self.account())[0],201)
        self.assertEqual(self.request("/demo/accounts",self.account())[1]["status"],"unchanged")
        self.assertEqual(self.request("/demo/accounts",self.account(platform="Windows"))[0],409)
        self.assertEqual(self.request("/demo/accounts")[1]["count"],2)

    def test_real_target_and_unknown_field_rejected(self):
        self.request("/demo/safes",self.safe())
        self.assertEqual(self.request("/demo/accounts",self.account(target="real.example.com"))[0],400)
        self.assertEqual(self.request("/demo/accounts",self.account(password="not-allowed"))[0],400)

    def test_unknown_route(self):
        self.assertEqual(self.request("/unknown")[0],404)

if __name__ == "__main__":
    unittest.main(verbosity=2)
