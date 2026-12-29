# MeaFolia local MCP preview

Start `python3 -B server.py` through a local stdio MCP client. Use an absolute path to the script when configuring your client. This offline example supports initialization, ping, tool discovery and calls for `find_common_slot`. It reads and writes newline-delimited JSON-RPC on standard streams. No socket, token or account is required.

Use the `input` object in `request.json` for the tool arguments. Expect 09:30–10:00 UTC. Only anonymous minute offsets on a single UTC day are accepted. This small transport example has no hosted endpoint or registry listing.

## Verify the tool

Run `python3 -B check.py`. This starts the supplied server as a child process, discovers its tool and verifies a shared slot, a missed overlap and a rejected input. The transport stays on standard streams. The server version identifies the existing transport. The preview client has a separate version.
