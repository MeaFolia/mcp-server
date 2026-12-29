"""Standalone offline stdio demo, MCP protocol 2025-11-25."""
import json
import sys
from find_slots import find_slots

VERSION = "2025-11-25"
WINDOW = {"type": "object", "additionalProperties": False,
          "required": ["start_minute", "end_minute"],
          "properties": {"start_minute": {"type": "integer", "minimum": 0, "maximum": 1439},
                         "end_minute": {"type": "integer", "minimum": 1, "maximum": 1440}}}
TOOL = {"name": "find_common_slot", "description": "Suggest the earliest shared UTC time interval locally.",
        "inputSchema": {"type": "object", "additionalProperties": False,
                        "required": ["windows", "duration_minutes"],
                        "properties": {"windows": {"type": "array", "minItems": 2, "maxItems": 8, "items": WINDOW},
                                       "duration_minutes": {"type": "integer", "minimum": 1, "maximum": 240}}}}


def serve():
    state = "new"
    for line in sys.stdin.buffer:
        result = {"jsonrpc": "2.0", "id": None}
        try:
            msg = json.loads(line)
            if (not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0"
                    or not isinstance(msg.get("method"), str)):
                raise ValueError
            method = msg["method"]
            if "id" not in msg:
                if method == "notifications/initialized" and state == "waiting":
                    state = "ready"
                continue
            if type(msg["id"]) not in (str, int):
                raise ValueError
            result["id"] = msg["id"]
            params = msg.get("params", {})
            if not isinstance(params, dict):
                result["error"] = {"code": -32602, "message": "Invalid params"}
            elif method == "initialize" and state == "new":
                result["result"] = {"protocolVersion": VERSION, "capabilities": {"tools": {}},
                                    "serverInfo": {"name": "meafolia-local", "version": "0.1.0-preview.3"}}
                state = "waiting"
            elif method == "ping":
                result["result"] = {}
            elif state != "ready":
                result["error"] = {"code": -32002, "message": "Initialization required"}
            elif method == "tools/list":
                result["result"] = {"tools": [TOOL]}
            elif method == "tools/call":
                if params.get("name") != TOOL["name"]:
                    result["error"] = {"code": -32602, "message": "Unknown tool"}
                else:
                    try:
                        output = find_slots(**params.get("arguments", {}))
                        content, failed = json.dumps(output), False
                    except (ValueError, TypeError):
                        content, failed = "Invalid anonymous time windows or duration.", True
                    result["result"] = {"content": [{"type": "text", "text": content}], "isError": failed}
            else:
                result["error"] = {"code": -32601, "message": "Method not found"}
        except (json.JSONDecodeError, UnicodeError, RecursionError):
            result["error"] = {"code": -32700, "message": "Parse error"}
        except ValueError:
            result["error"] = {"code": -32600, "message": "Invalid request"}
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    serve()
