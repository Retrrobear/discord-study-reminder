import os
import json
import urllib.request

webhook_url = os.environ["DISCORD_WEBHOOK_URL"]
user_id = os.environ["DISCORD_USER_ID"]

message = (
    f"<@{user_id}> It’s 6 PM — time for your study session!\n"
    "Work through today’s Excel/SQL tasks and complete 30 minutes of German A1."
)

payload = json.dumps({
    "content": message,
    "allowed_mentions": {"users": [user_id]}
}).encode("utf-8")

request = urllib.request.Request(
    webhook_url,
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request, timeout=20) as response:
    print(f"Discord responded: {response.status}")
