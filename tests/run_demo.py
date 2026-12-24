"""Exercise the mock data flow using CSV and HTTP; no real PAM connection."""
import csv
import json
from pathlib import Path
import sys
import threading
import urllib.error
import urllib.request
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "mock-api"))
from server import make_server

def request(base, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(base+path, data=data, headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req, timeout=3) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as r:
        return r.code, json.load(r)

server = make_server(0)
worker = threading.Thread(target=server.serve_forever, daemon=True)
worker.start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    for collection, filename, fields in [
        ("safes","safes.csv",{"Name":"name","Owner":"owner","Approval":"approval"}),
        ("accounts","accounts.csv",{"AccountName":"accountName","Target":"target","Safe":"safe","Platform":"platform","Approval":"approval"})]:
        print(f"DEMO {collection.upper()}")
        with (root/"sample-data"/filename).open() as f:
            for row in csv.DictReader(f):
                body={out:row[src] for src,out in fields.items()}
                code,result=request(base,f"/demo/{collection}",body)
                print(f"{row[next(iter(fields))]}: HTTP {code}, {result.get('status', result.get('error'))}")
    for resource in ("safes","accounts"):
        _,result=request(base,f"/demo/{resource}")
        print(f"Final {resource}: {result['count']}")
        assert result["count"]==4
finally:
    server.shutdown(); server.server_close(); worker.join()
