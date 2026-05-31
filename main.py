import os
import json
import requests
import instaloader

USERNAME = os.environ["fta320.es"]
WEBHOOK_URL = os.environ["https://discord.com/api/webhooks/1510774812425982102/xsYbCIPFV-d67BLLbLchTZwz_zIkvIKBCw4yZStzgML_qouGZjNt6VjFFEckGFtLINab"]

STATE_FILE = "last_post.txt"

L = instaloader.Instaloader()

profile = instaloader.Profile.from_username(L.context, USERNAME)

latest_post = next(profile.get_posts())
shortcode = latest_post.shortcode

last_seen = None

if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as f:
        last_seen = f.read().strip()

if shortcode != last_seen:
    post_url = f"https://www.instagram.com/p/{shortcode}/"

    requests.post(
        WEBHOOK_URL,
        json={"content": f"📸 Nueva publicación de @{USERNAME}\n{post_url}"}
    )

    with open(STATE_FILE, "w") as f:
        f.write(shortcode)