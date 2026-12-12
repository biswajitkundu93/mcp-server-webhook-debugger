"""MCP Server for Webhook Signature Verification and Payload Inspection."""

import hashlib
import hmac
import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("webhook-debugger")


@mcp.tool()
def verify_hmac_signature(payload: str, secret: str, signature_hex: str) -> dict:
    """Verify an HMAC-SHA256 webhook signature in constant time."""
    expected = hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()
    valid = hmac.compare_digest(expected, signature_hex.lower().removeprefix("sha256="))
    return {"valid": valid, "algorithm": "HMAC-SHA256"}


@mcp.tool()
def inspect_webhook_payload(raw_json: str) -> dict:
    """Parse a JSON webhook payload and extract top-level event metadata."""
    data = json.loads(raw_json)
    return {
        "keys": list(data.keys()) if isinstance(data, dict) else [],
        "event": data.get("event") or data.get("type") if isinstance(data, dict) else None,
        "timestamp": data.get("timestamp") or data.get("created_at") if isinstance(data, dict) else None,
    }


if __name__ == "__main__":
    mcp.run()
