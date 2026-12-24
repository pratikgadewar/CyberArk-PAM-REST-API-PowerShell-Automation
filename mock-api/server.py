"""Local-only, fictional PAM metadata API. Not CyberArk software or API compatibility."""
import argparse
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SAFE_RE = re.compile(r"DEMO-[A-Z0-9-]{1,45}")
ACCOUNT_RE = re.compile(r"demo-[a-z0-9-]{1,40}")
TARGET_RE = re.compile(r"[a-z0-9-]{1,45}\.example\.invalid")
OWNER_RE = re.compile(r"Demo[A-Za-z0-9-]{1,32}")
PLATFORMS = {"Windows", "Linux", "Database"}
SEED_SAFE = {"name": "DEMO-BASELINE", "owner": "DemoOps", "approval": "APPROVED"}
SEED_ACCOUNT = {"accountName": "demo-baseline", "target": "baseline.example.invalid",
                "safe": "DEMO-BASELINE", "platform": "Linux", "approval": "APPROVED"}

class DemoStore:
    def __init__(self):
        self.lock = threading.Lock()
        self.safes = {SEED_SAFE["name"]: SEED_SAFE.copy()}
        self.accounts = {(SEED_ACCOUNT["accountName"], SEED_ACCOUNT["target"]): SEED_ACCOUNT.copy()}

    def list_records(self, collection):
        with self.lock:
            records = self.safes if collection == "safes" else self.accounts
            return [v.copy() for _, v in sorted(records.items())]

    def create_safe(self, data):
        if set(data) != {"name", "owner", "approval"} or not all(isinstance(v, str) for v in data.values()):
            return 400, {"error": "Expected name, owner and approval only."}
        if not SAFE_RE.fullmatch(data["name"]) or not OWNER_RE.fullmatch(data["owner"]):
            return 400, {"error": "Use fictional DEMO- Safe and Demo owner labels."}
        if data["approval"] != "APPROVED":
            return 403, {"error": "Demonstration approval required."}
        with self.lock:
            existing = self.safes.get(data["name"])
            if existing is not None:
                if existing == data:
                    return 200, {"status": "unchanged", "item": existing.copy()}
                return 409, {"error": "Safe name exists with different metadata."}
            self.safes[data["name"]] = data.copy()
        return 201, {"status": "created", "item": data}

    def create_account(self, data):
        if set(data) != {"accountName", "target", "safe", "platform", "approval"} or not all(isinstance(v, str) for v in data.values()):
            return 400, {"error": "Expected accountName, target, safe, platform and approval only."}
        if not ACCOUNT_RE.fullmatch(data["accountName"]) or not TARGET_RE.fullmatch(data["target"]) or not SAFE_RE.fullmatch(data["safe"]) or data["platform"] not in PLATFORMS:
            return 400, {"error": "Invalid fictional account, target, Safe or demo platform."}
        if data["approval"] != "APPROVED":
            return 403, {"error": "Demonstration approval required."}
        key = (data["accountName"], data["target"])
        with self.lock:
            if data["safe"] not in self.safes:
                return 409, {"error": "Create the fictional Safe first."}
            existing = self.accounts.get(key)
            if existing is not None:
                if existing == data:
                    return 200, {"status": "unchanged", "item": existing.copy()}
                return 409, {"error": "Account-target pair exists with different metadata."}
            self.accounts[key] = data.copy()
        return 201, {"status": "created", "item": data}

class DemoHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        content = json.dumps(data, sort_keys=True).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "environment": "fictional-local-demo"})
        elif self.path in ("/demo/safes", "/demo/accounts"):
            collection = self.path.rsplit("/", 1)[1]
            data = self.server.store.list_records(collection)
            self.send_json(200, {"count": len(data), "items": data})
        else:
            self.send_json(404, {"error": "Unknown demo route."})

    def do_POST(self):
        if self.path not in ("/demo/safes", "/demo/accounts"):
            self.send_json(404, {"error": "Unknown demo route."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 1 <= length <= 8192:
                raise ValueError("Request size outside allowed range")
            if not self.headers.get("Content-Type", "").startswith("application/json"):
                raise ValueError("JSON required")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("Object required")
        except (ValueError, UnicodeError):
            self.send_json(400, {"error": "Invalid JSON request."})
            return
        action = self.server.store.create_safe if self.path.endswith("/safes") else self.server.store.create_account
        status, response = action(data)
        self.send_json(status, response)

    def log_message(self, fmt, *args):
        # Avoid logging request metadata or bodies.
        pass

def make_server(port=8765):
    server = ThreadingHTTPServer(("127.0.0.1", port), DemoHandler)
    server.store = DemoStore()
    return server

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with make_server(args.port) as server:
        print(f"Fictional local PAM API listening on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped. All demo data is discarded.")
