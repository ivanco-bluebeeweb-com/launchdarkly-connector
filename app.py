"""Extension declaration, capabilities, health check for LaunchDarkly Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "launchdarkly-connector",
    version="0.1.0",
    display_name="LaunchDarkly",
    icon="icon.svg",
    capabilities=["launchdarkly:manage"],
    description="Official Imperal connector for LaunchDarkly (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("launchdarkly_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} LaunchDarkly connection(s) configured." if count else "Not connected yet."
    }

# Declared secrets (SDK 6.21.0 manifest parity)
ext.secret(
    name='launchdarkly_connector_connections',
    description='Stored encrypted connections and credentials for launchdarkly-connector',
    required=False,
)
