---
title: The $6.3B Binance Hack: Cryptography Held, Authorization Did Not
description: How the attacker behind the 29 October 2026 Binance hack used fake job interviews and infected machines to reach the signing system — and why a single point of authorization should never decide everything.
date: 2026-12-15
lang: en
slug: vzlom-binance-6-3-mlrd-en
group: vzlom-binance-6-3-mlrd
---

![The $6.3B Binance Hack: Cryptography Held, Authorization Did Not](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/vzlom-binance-6-3-mlrd.jpg)

On 29 October about $6.3 billion was drained from Binance hot wallets across ten networks. On 3 November the exchange published a post-mortem — and it describes no break of cryptography. Binance found no sign that a private key had leaked.

**How it happened (per the post-mortem and analyses):**

- June: an engineer installed a tampered development package — the attacker got a first foothold and learned who was responsible for what
- September: another engineer received a fake job offer. An "HR" contact with real photos, a video interview and, at the end, a "test assignment" with malicious code
- October: through infected computers the attacker reached colleagues' machines and a deployment access token
- 29 October: with that access he reached the service that signs withdrawals — and the money left on behalf of Binance's own system

The keys were held with MPC, a scheme in which nobody holds the full key. It did not help: the attacker controlled not the key but the system that signs. The FBI attributed the attack to the North Korean group TraderTraitor. Binance said it covers the losses from its own funds.

**The lesson that matters more than the amount:**

Cryptography held. The authorization layer did not. This is not only about exchanges: if all your funds are reachable from one device or through one set of keys, compromising that point means losing everything.

**How this class of hole is closed by design.** In a non-custodial vault a withdrawal needs two independent signatures. If the keys live on different devices, an infected laptop alone gives the attacker nothing: one key is not enough to send funds to someone else's address. That is how AnchorVaultCoin works: funds sit in a smart contract, the keys stay with you. And if your main wallet is compromised, the Recovery key lets you move the vault out of reach; the emergency address cannot be swapped quickly — a change waits 7 days and can be cancelled.

Try it without risk: the app has a training mode on the Sepolia testnet — create a vault and make a withdrawal with play money. Download only from the official website: anchorvaultcoin.com

**Sources:**

- [Binance post-mortem](https://www.binance.com/square/post/384314395829022)
- [Cointelegraph: fake job interviews and the Binance hack](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack)

---

**AnchorVaultCoin:** [website](https://anchorvaultcoin.com/) · [Hexens audit (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf) · [contract on Etherscan](https://etherscan.io/address/0xAc362D7bFCe7a4475873C37A0A96F2CE5C00E929#code) · [video overview](https://youtu.be/pwXZdISSNao) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin) · [Discord](https://discord.gg/ydKjw4pAwH)
