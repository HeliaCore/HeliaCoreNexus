"""Example 04: Slack bot with HeliaCoreNexus agent backend.

Demonstrates:
- Configuring a Slack channel adapter
- Receiving messages from Slack
- Routing to agents and sending responses

Note: This example requires Slack app credentials.
For testing without credentials, use the mock channel adapter.

Usage:
    export HELIACORE_SLACK_BOT_TOKEN=xoxb-your-token
    export HELIACORE_SLACK_SIGNING_SECRET=your-secret
    python bot.py
"""

import os
import uvicorn
from fastapi import FastAPI, Request, Response

app = FastAPI(title="HeliaCoreNexus Slack Bot Example")

# In production, the channel adapter handles all of this automatically.
# This example shows the underlying message flow.

NEXUS_URL = os.getenv("NEXUS_URL", "http://localhost:8080")
SLACK_TOKEN = os.getenv("HELIACORE_SLACK_BOT_TOKEN", "")
SLACK_SECRET = os.getenv("HELIACORE_SLACK_SIGNING_SECRET", "")


@app.post("/slack/events")
async def slack_events(request: Request):
    """Handle incoming Slack events.

    In production, HeliaCoreNexus handles this at:
    POST /v1/channels/slack/webhook
    """
    body = await request.json()

    # Slack URL verification challenge
    if body.get("type") == "url_verification":
        return {"challenge": body["challenge"]}

    # Process message events
    event = body.get("event", {})
    if event.get("type") == "message" and not event.get("bot_id"):
        user_text = event.get("text", "")
        channel_id = event.get("channel", "")

        print(f"Received from Slack: {user_text}")

        # Route to HeliaCoreNexus gateway
        import httpx

        response = httpx.post(
            f"{NEXUS_URL}/v1/gateway/a2a/by-skill/customer-service",
            json={
                "jsonrpc": "2.0",
                "id": "slack-msg",
                "method": "message/send",
                "params": {
                    "message": {
                        "role": "user",
                        "messageId": event.get("ts", ""),
                        "parts": [{"kind": "text", "text": user_text}],
                    }
                },
            },
        )

        # Send response back to Slack
        if response.status_code == 200:
            result = response.json()
            answer = _extract_text(result)
            _send_slack_message(channel_id, answer)

    return Response(status_code=200)


def _extract_text(a2a_response: dict) -> str:
    """Extract text from A2A JSON-RPC response."""
    result = a2a_response.get("result", {})
    artifacts = result.get("artifacts", [])
    for artifact in artifacts:
        for part in artifact.get("parts", []):
            if part.get("kind") == "text":
                return part["text"]
    return "I couldn't process that request."


def _send_slack_message(channel_id: str, text: str):
    """Send a message back to Slack."""
    import httpx

    httpx.post(
        "https://slack.com/api/chat.postMessage",
        headers={"Authorization": f"Bearer {SLACK_TOKEN}"},
        json={"channel": channel_id, "text": text},
    )


if __name__ == "__main__":
    if not SLACK_TOKEN:
        print("Set HELIACORE_SLACK_BOT_TOKEN to run with real Slack.")
        print("Starting in mock mode for demonstration...")

    uvicorn.run(app, host="0.0.0.0", port=3000)
