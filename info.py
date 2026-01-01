from http.server import BaseHTTPRequestHandler
import json
import requests
import os
from urllib.parse import urlparse, parse_qs

PRIVATE_KEY = os.environ.get("mkdevClT5NtYU9f5n_unlimited_1")
PUBLIC_KEY = os.environ.get("CODEX-INFO")
BASE_URL = "https://smm.mksocial.site/api/ff"

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        uid = query.get("uid", [None])[0]
        user_key = query.get("key", [None])[0]

        if not uid or not user_key:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "uid and key are required"
            }).encode())
            return

        if user_key != PUBLIC_KEY:
            self.send_response(403)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "Invalid API key"
            }).encode())
            return

        try:
            res = requests.get(
                BASE_URL,
                params={"uid": uid, "key": PRIVATE_KEY},
                timeout=10
            )

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(res.json()).encode())

        except Exception as e:
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "Upstream error",
                "detail": str(e)
            }).encode())
