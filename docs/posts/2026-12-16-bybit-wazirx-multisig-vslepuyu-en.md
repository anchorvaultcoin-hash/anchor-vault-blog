---
title: Multisig Did Not Save $1.5B: How Bybit and WazirX Signers Signed Blind
description: Analysis of the Bybit (2025) and WazirX (2024) thefts: a tampered multisig interface, blind signing on hardware wallets, and which controls limit this kind of damage.
date: 2026-12-16
lang: en
slug: bybit-wazirx-multisig-vslepuyu-en
group: bybit-wazirx-multisig-vslepuyu
---

![Multisig Did Not Save $1.5B: How Bybit and WazirX Signers Signed Blind](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/bybit-wazirx-multisig-vslepuyu.jpg)

On 21 February 2025 about $1.46 billion in ETH was taken from Bybit in a single transaction — the largest theft at that time. Half a year earlier, on 18 July 2024, WazirX lost $235 million in a similar way. The scheme was the same in both cases, and it is scarier than any smart-contract exploit.

**How it happened at Bybit:**

- The attackers did not hack Bybit itself but the computer of a developer at Safe{Wallet} — the service Bybit used to manage its cold multisig wallet
- Malicious code was injected into the Safe interface and fired only for Bybit's wallet. Other users saw an honest interface
- On the day of the attack Bybit made a routine transfer from cold to hot wallet. The interface showed the signers exactly that, but a different transaction went on-chain — a change of the wallet's logic that handed the attackers full control
- The signers confirmed it on hardware wallets without seeing the real meaning of the transaction
- Soon after the theft the malicious code was removed from Safe. The attack was attributed to North Korea's Lazarus Group

WazirX followed the same scenario: a 6-signer multisig (5 from the exchange and 1 from custodian Liminal), hardware wallets, an address whitelist. Yet the signers saw one thing in the interface and signed another.

**The lesson that matters more than the amounts:**

Multisig protects against the theft of one key. But if all signers look at the same tampered interface, they all sign the same lie. And a hardware wallet in blind-signing mode confirms bytes, not meaning.

**How this class of attack is closed.** A withdrawal in AnchorVaultCoin requires a signature from your wallet and a separate Main key. If the keys live on different devices, an infected laptop gives the attacker only one key — and one key is not enough to send funds to someone else's address. If your main wallet is compromised anyway, the Recovery key lets you move the vault to a safe address; the emergency address cannot be swapped quickly — a change waits 7 days and can be cancelled.

Try it without risk: the app has a training mode on the Sepolia testnet — create a vault and make a withdrawal with play money. Download only from the official website: anchorvaultcoin.com

**Sources:**

- [Cyfrin: Bybit exploit analysis](https://www.cyfrin.io/blog/safe-wallet-hack-bybit-exploit)
- [Communications of the ACM: Behind the Bybit theft](https://cacm.acm.org/news/behind-the-bybit-crypto-theft/)
- [Wikipedia: 2024 WazirX hack](https://en.wikipedia.org/wiki/2024_WazirX_hack)

---

**AnchorVaultCoin:** [website](https://anchorvaultcoin.com/) · [Hexens audit (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf) · [contract on Etherscan](https://etherscan.io/address/0xAc362D7bFCe7a4475873C37A0A96F2CE5C00E929#code) · [video overview](https://youtu.be/pwXZdISSNao) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin) · [Discord](https://discord.gg/ydKjw4pAwH)
