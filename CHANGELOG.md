# Changes

Notable changes on ergoscan.me and api.ergoscan.me, newest first.

## December 2026
- API: `/api/v1/tokens?query=` searches tokens by name, as `/api/v1/tokens/search` (the list used to ignore the word).
- MCP server 0.8.0: who an address deals with, links between several addresses, and address history filtered by direction, counterparty, amount or token.
- API: address transactions with `fromHeight` / `toHeight` add `totalExact: false` when `total` is only an upper bound (the whole history: counting a wide window on a busy address is too slow).
- NFT pictures, the DeFi and statistics pages and NFT collections open without waiting for a refresh.
- MCP server for AI apps: add `https://mcp.ergoscan.me` to Grok, Claude, ChatGPT or Cursor ([ergoscan/mcp](https://github.com/ergoscan/mcp)).
- Times in lists and on transaction pages now show their time zone (UTC, UTC+3 …).
- A block without a reward transaction credits the miner with the fees only.
- Tokens sorted by holders follow the holder count shown on the page.
- Rosen Bridge page redesigned, with volume in USD.
- Transaction pages show the value at the time of the transaction next to today's.
- API: `globalIndex` on boxes and transactions matches the Ergo node's own index.

## November 2026
- API: `/api/v1` and `/api/v0` answer on Explorer API paths, so a wallet can point its explorer host at `api.ergoscan.me`.
- SigmaFi V2 bonds and orders.
- Network statistics: 30+ charts with CSV export.
- DeFi section: ErgoDEX, SigmaUSD, Dexy, SigmaFi, Lithos, Duckpools, Gluon, MachinaFi, Off the Grid, Phoenix and Basis.
