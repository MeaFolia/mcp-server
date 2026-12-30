# MeaFolia MCP Server (`com.meafolia/scheduling`)

Model Context Protocol (MCP) server for MeaFolia's anonymous UTC slot finder (`find_common_slot`). Zero fees (`fee_minor: 0`), read-only (`readOnlyHint: true`), no accounts, no bookings, no calendar access.

## Option 1: Hosted Remote MCP (Streamable HTTP)

Connect any MCP client that supports Streamable HTTP (`2025-11-25`) directly to:

```text
https://api.meafolia.com/mcp
```

Example MCP client configuration:

```json
{
  "mcpServers": {
    "meafolia-scheduling": {
      "type": "streamable-http",
      "url": "https://api.meafolia.com/mcp"
    }
  }
}
```

Registry metadata is defined in [server.json](server.json) (`com.meafolia/scheduling`).

## Option 2: Local Offline stdio MCP

Start `python3 -B server.py` through a local stdio MCP client using an absolute path to `server.py` (Python 3.8+, zero external dependencies). It supports `initialize`, `ping`, `tools/list`, and `tools/call` for `find_common_slot` over newline-delimited JSON-RPC.

### Verify local stdio transport

```bash
python3 -B check.py
```

`check.py` spawns `server.py`, discovers `find_common_slot`, and verifies a found slot (`09:30–10:00 UTC`), a `no_overlap` case (`61` minutes), and rejected invalid input.

## License

MIT — see [LICENSE](LICENSE).
