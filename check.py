"""Run one anonymous fixture and two controls in an isolated stdio subprocess."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def check():
    sample = json.loads((HERE / "request.json").read_bytes())["input"]
    expected = json.loads((HERE / "expected.json").read_bytes())
    def message(idx, method, params):
        obj = {"jsonrpc": "2.0", "method": method, "params": params}
        if idx is not None:
            obj["id"] = idx
        return json.dumps(obj)
    def call(idx, body):
        return message(idx, "tools/call", {"name": "find_common_slot", "arguments": body})
    messages = [message(1, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                "clientInfo": {"name": "meafolia-check", "version": "0.1.0-preview.4"}}),
                message(None, "notifications/initialized", {}), message(2, "tools/list", {}),
                call(3, sample), call(4, dict(sample, duration_minutes=61)), call(5, dict(sample, extra=True))]
    proc = subprocess.run([sys.executable, "-B", str(HERE / "server.py")], cwd=HERE,
                          input=("\n".join(messages) + "\n").encode(), timeout=10,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    records = [json.loads(row) for row in proc.stdout.splitlines()]
    if [r["id"] for r in records] != [1, 2, 3, 4, 5]:
        raise ValueError("unexpected response IDs")
    init, tools, positive, negative, invalid = [r["result"] for r in records]
    if (init["protocolVersion"] != "2025-11-25" or tools["tools"][0]["name"] != "find_common_slot"
            or positive["isError"] or json.loads(positive["content"][0]["text"]) != expected
            or negative["isError"] or json.loads(negative["content"][0]["text"])["reason"] != "no_overlap"
            or invalid["isError"] is not True):
        raise ValueError("unexpected tool response")
    print("PASS  find_common_slot   09:30-10:00 UTC   no_overlap   invalid_input")


if __name__ == "__main__":
    check()
