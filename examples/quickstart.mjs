// Tutorial 4 — Fetch the network in Node.js (18+, global fetch).
// Run:  node quickstart.mjs
const API_KEY = "4670f468049bbee2260";
const BASE = "https://online.nsmart.rs";

async function getNetwork() {
  const res = await fetch(`${BASE}/publicapi/v1/networkextended.php`, {
    headers: { "X-Api-Authentication": API_KEY },
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

const net = await getNetwork();
console.log(
  `cities: ${net.cities.length}, stations: ${net.stations.length}, lines: ${net.lines.length}`
);
