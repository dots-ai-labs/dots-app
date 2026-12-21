#!/usr/bin/env python3
"""Send one chat message to the DOTs API.

Flow (see ../docs/api.md):
  1. GET  https://dots.pm/api/nonce?address=0xYOUR_ADDRESS
  2. Sign the returned message with your wallet (personal_sign).
  3. POST https://dots.pm/v1/chat/completions with the signature headers.

The script uses only the Python standard library. It never asks for a
private key or a seed phrase: you sign in your own wallet and paste the
signature. Each sign-in message is single-use, so the script requests a
fresh nonce on every run.

Usage:
  python3 chat.py 0xYOUR_ADDRESS ["Your message"]
"""

import json
import sys
import urllib.request

BASE = "https://dots.pm"
MODEL = "Claude Opus 5.5"


def http_json(url, data=None, headers=None):
    hdrs = {"User-Agent": "dots-api-example/1.0", "Accept": "application/json"}
    hdrs.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=hdrs)
    try:
        with urllib.request.urlopen(req) as res:
            return res.status, json.loads(res.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            return e.code, json.loads(body)
        except json.JSONDecodeError:
            return e.code, {"raw": body}


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 chat.py 0xYOUR_ADDRESS [\"Your message\"]")
        return 1
    address = sys.argv[1]
    message = sys.argv[2] if len(sys.argv) > 2 else "Hello"

    status, nonce = http_json(f"{BASE}/api/nonce?address={address}")
    if status != 200:
        print(f"Nonce request failed ({status}): {json.dumps(nonce)}")
        return 1

    print("Sign this exact message with your wallet (personal_sign):")
    print("---")
    print(nonce["message"])
    print("---")
    signature = input("Paste the signature (0x...): ").strip()

    payload = json.dumps({
        "model": MODEL,
        "messages": [{"role": "user", "content": message}],
    }).encode("utf-8")

    status, result = http_json(
        f"{BASE}/v1/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "X-DOTs-Address": address,
            "X-DOTs-Signature": signature,
        },
    )
    print(f"HTTP {status}")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
