
import os
import json
import urllib.request
import urllib.error

webhook_url = os.environ["DISCORD_WEBHOOK_URL"]
user_id = os.environ["DISCORD_USER_ID"]

payload = json.dumps({
    "content": f"<@{user_id}> It's study time! Complete today's Excel/SQL tasks and 30 minutes of German A1.",
    "allowed_mentions": {"users": [user_id]}
}).encode("utf-8")

request = urllib.request.Request(
    webhook_url,
    data=payload,
    headers={
    "Content-Type": "application/json",
    "User-Agent": "DiscordBot (https://github.com, 1.0)"
},
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        print("Reminder sent successfully!")
except urllib.error.HTTPError as error:
    print("Discord error:", error.code)
    print("Details:", error.read().decode("utf-8"))
    raise
