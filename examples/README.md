# Examples

Small programs that read the ErgoScan API. None of them need a key or a dependency.

| File | What it prints |
| --- | --- |
| [`js/address.mjs`](js/address.mjs) | ERG balance, tokens and the last five transactions of an address (Node.js 18+) |
| [`python/address.py`](python/address.py) | The same in Python 3.8+ |

```sh
node js/address.mjs <address>
python3 python/address.py <address>
```

## Which prefix to use

- **`/v1`** returns amounts as decimal strings, so any language can read them exactly. The examples use it.
- **`/api/v1`** follows the Explorer API shape: amounts are JSON numbers, exact past 2^53. Plain `JSON.parse` in JavaScript rounds large values, so use a big-number parser there.
- **`/api/v0`** keeps the older v0 paths for programs that still call them.

The full list of paths is in the [interactive docs](https://api.ergoscan.me/docs) and in the [OpenAPI spec](https://api.ergoscan.me/openapi.json).
