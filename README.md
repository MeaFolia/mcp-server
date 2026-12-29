# MeaFolia local MCP preview

Start `python3 -B server.py` through a local stdio MCP client. Use an absolute path to the script when configuring your client. This offline example supports initialization, ping, tool discovery and calls for `find_common_slot`. It reads and writes newline-delimited JSON-RPC on standard streams. No socket, token or account is required.

Use the `input` object in `request.json` for the tool arguments. Expect 09:30–10:00 UTC. Only anonymous minute offsets on a single UTC day are accepted. This small transport example has no hosted endpoint or registry listing.
