#!/usr/bin/env node
/*
 * Send one chat message to the DOTs API.
 *
 * Flow (see ../docs/api.md):
 *   1. GET  https://dots.pm/api/nonce?address=0xYOUR_ADDRESS
 *   2. Sign the returned message with your wallet (personal_sign).
 *   3. POST https://dots.pm/v1/chat/completions with the signature headers.
 *
 * Uses only the Node.js standard runtime (fetch, Node 18 or newer).
 * It never asks for a private key or a seed phrase: you sign in your own
 * wallet and paste the signature. Each sign-in message is single-use, so
 * the script requests a fresh nonce on every run.
 *
 * Usage:
 *   node chat.js 0xYOUR_ADDRESS ["Your message"]
 */

const readline = require("node:readline/promises");

const BASE = "https://dots.pm";
const MODEL = "Claude Opus 5.5";

async function main() {
  const address = process.argv[2];
  const message = process.argv[3] || "Hello";
  if (!address) {
    console.log('Usage: node chat.js 0xYOUR_ADDRESS ["Your message"]');
    process.exit(1);
  }

  const nonceRes = await fetch(`${BASE}/api/nonce?address=${address}`);
  const nonce = await nonceRes.json();
  if (!nonceRes.ok) {
    console.log(`Nonce request failed (${nonceRes.status}):`, JSON.stringify(nonce));
    process.exit(1);
  }

  console.log("Sign this exact message with your wallet (personal_sign):");
  console.log("---");
  console.log(nonce.message);
  console.log("---");

  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  const signature = (await rl.question("Paste the signature (0x...): ")).trim();
  rl.close();

  const res = await fetch(`${BASE}/v1/chat/completions`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-DOTs-Address": address,
      "X-DOTs-Signature": signature,
    },
    body: JSON.stringify({
      model: MODEL,
      messages: [{ role: "user", content: message }],
    }),
  });

  const result = await res.json().catch(() => ({}));
  console.log(`HTTP ${res.status}`);
  console.log(JSON.stringify(result, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
