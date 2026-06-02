import os, requests
def send_discord(message):
    webhook = os.getenv("DISCORD_WEBHOOK")
    if webhook:
        requests.post(webhook, json={"content": message}, timeout=15)
