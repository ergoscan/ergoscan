<p align="center"><img src="brand/banner.png" alt="ErgoScan, an independent explorer for the Ergo blockchain" width="100%"></p>

<p align="center">
<a href="https://ergoscan.me">ergoscan.me</a> ·
<a href="https://api.ergoscan.me/docs">API docs</a> ·
<a href="https://mcp.ergoscan.me">MCP for AI apps</a> ·
<a href="https://x.com/ergoscan_me">X</a>
</p>

ErgoScan reads the Ergo chain with its own node and its own index. This repository is its public home on GitHub. It holds the API description, examples and brand files, and it is the place to report problems. The explorer's own code is not published here.

## On ergoscan.me

- **Chain:** blocks, transactions explained in plain words, addresses, tokens and NFTs, the mempool.
- **Network:** storage rent, oracle pools, fees, node versions, 30+ charts with CSV export.
- **DeFi:** ErgoDEX, SigmaUSD, Dexy, SigmaFi, Lithos, Duckpools, Gluon, MachinaFi, Off the Grid, Phoenix and Basis, plus Rosen Bridge.
- **Tools:** address and ErgoTree decoder, contract template, compare two contracts, token check, check and send a transaction, payment QR, address history as CSV, storage rent calculator, labels and notes, ERG and nanoERG units.

## API

Base URL: `https://api.ergoscan.me`. No key is needed, and CORS is open to every origin.

| Prefix | Shape |
| --- | --- |
| `/api/v1` | Explorer API paths and response shape. A wallet or app can point its explorer host at `api.ergoscan.me`. |
| `/api/v0` | The older v0 Explorer API paths. |
| `/v1` | ErgoScan's own shape: most amounts as decimal strings, a plain-words summary on transactions, streams as JSON arrays. |

- Interactive docs: https://api.ergoscan.me/docs
- OpenAPI spec: https://api.ergoscan.me/openapi.json

### Rate limits

| What | Limit per IP |
| --- | --- |
| Reads | 120 requests a minute |
| Wallet history (`GET /api/v1/addresses/{address}/transactions`) | 1,200 a minute, at most 2 at once |
| Submit (`POST /api/v1/mempool/transactions/submit`) | 10 a minute, at most 2 in flight |
| Streams | at most 2 at once on the host |

Over a limit the API answers HTTP 429 with `retryAfterSec`.

### Quick start

```sh
# Network state
curl -s https://api.ergoscan.me/api/v1/info

# Latest blocks
curl -s 'https://api.ergoscan.me/api/v1/blocks?limit=5'

# A token (SigUSD)
curl -s https://api.ergoscan.me/api/v1/tokens/03faf2cb329f2e90d6d23b58d91bbb6c046aa143261cc21f52fbe2824bfcbf04

# Confirmed balance of an address
curl -s https://api.ergoscan.me/api/v1/addresses/<address>/balance/confirmed
```

On `/api/v1`, nanoERG and token amounts are JSON numbers, printed exactly past 2^53. Read them with a big-number JSON parser, or use `/v1`, which returns them as strings. More in [`examples/`](examples/).

## AI apps

Add `https://mcp.ergoscan.me` to Grok, Claude, ChatGPT, Cursor or any app that takes an MCP server by URL, and ask about Ergo in plain words: what a transaction did, who owns an address, where the money went, which token is the real one, who holds a token and what it is worth, what a contract checks, NFTs, what moves in DeFi, on the price oracles and over the Rosen bridge. Nothing to install, no key. How to connect: [mcp.ergoscan.me](https://mcp.ergoscan.me). Code and the npm package: [ergoscan/mcp](https://github.com/ergoscan/mcp).

On ergoscan.me, address, transaction, token and block pages have an «Ask your AI» button. It gives you a ready question with the full id to paste into your AI app, lists what the app will read through the MCP server, and has the one-click links to connect it.

## Tools

- [mcp](https://github.com/ergoscan/mcp) (`npx -y ergoscan-mcp`): the MCP server behind mcp.ergoscan.me, 28 tools (all read-only except `report_problem`) with typed results, cards for apps with MCP Apps, and 4 prompts, to run yourself.
- [ergoscan-js](https://github.com/ergoscan/ergoscan-js) (`npm install ergoscan`): a TypeScript client for the API with no dependencies. It keeps amounts exact, pages through long lists and retries when the API asks it to wait.
- [skills](https://github.com/ergoscan/skills): Agent Skills that let an AI agent explain a transaction, describe an address or trace funds, with a link for every fact. Install with `npx skills add ergoscan/skills`.

## Report a problem

- **A bug, or wrong data on a page:** [open an issue](../../issues/new/choose). A link to the page and what you expected help most.
- **An idea or a missing feature:** the same place.
- **A security problem:** see [SECURITY.md](SECURITY.md). Please do not open a public issue for it.

## License

The examples and documentation in this repository are under the [MIT license](LICENSE). The ErgoScan name and logo are not covered by it. See [`brand/`](brand/) for how to use them.
