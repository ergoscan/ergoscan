// Balance, tokens and recent transactions of an Ergo address.
// Node.js 18+ (built-in fetch), no dependencies.
// Usage: node address.mjs <address>
const API = 'https://api.ergoscan.me';

const address = process.argv[2];
if (!address) {
  console.error('usage: node address.mjs <address>');
  process.exit(1);
}

const res = await fetch(`${API}/v1/addresses/${address}`);
if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}
const a = await res.json();

// /v1 returns amounts as decimal strings, so BigInt keeps them exact.
const erg = (nano) => {
  const n = BigInt(nano);
  const s = (n < 0n ? -n : n).toString().padStart(10, '0');
  return `${n < 0n ? '-' : ''}${s.slice(0, -9)}.${s.slice(-9)}`;
};

console.log(a.name?.name ? `${a.address} (${a.name.name})` : a.address);
console.log(`ERG: ${erg(a.balance.confirmedNanoErg)}`);
for (const t of a.balance.tokens) {
  console.log(`Token ${t.name ?? t.tokenId}: ${t.amount} (raw units)`);
}
console.log('Recent transactions:');
for (const tx of a.recentTxs.slice(0, 5)) {
  const when = new Date(tx.timestamp).toISOString().slice(0, 19) + 'Z';
  console.log(`  ${when}  ${tx.id}  ${tx.meaning?.action ?? ''}`);
}
