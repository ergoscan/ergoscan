"""Balance, tokens and recent transactions of an Ergo address.

Python 3.8+, standard library only.
Usage: python3 address.py <address>
"""
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from decimal import Decimal

API = "https://api.ergoscan.me"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python3 address.py <address>")
    url = f"{API}/v1/addresses/{sys.argv[1]}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "ergoscan-example"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            a = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')}")

    # /v1 returns amounts as decimal strings, so Decimal keeps them exact.
    erg = Decimal(a["balance"]["confirmedNanoErg"]) / Decimal(10**9)
    name = (a.get("name") or {}).get("name")
    print(f"{a['address']} ({name})" if name else a["address"])
    print(f"ERG: {erg:.9f}")
    for t in a["balance"]["tokens"]:
        print(f"Token {t.get('name') or t['tokenId']}: {t['amount']} (raw units)")
    print("Recent transactions:")
    for tx in a["recentTxs"][:5]:
        when = datetime.fromtimestamp(tx["timestamp"] / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        action = (tx.get("meaning") or {}).get("action", "")
        print(f"  {when}  {tx['id']}  {action}")


if __name__ == "__main__":
    main()
