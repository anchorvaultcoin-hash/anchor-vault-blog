---
title: How to Use AnchorVaultCoin: Create a Vault, Deposit, Withdraw and What to Do If You Lose Your Keys
description: Step-by-step AnchorVaultCoin guide: how to create a vault, deposit and withdraw, and what to do if you lose your keys — panic withdrawal, emergency address and theft protection.
date: 2026-08-02
lang: en
slug: kak-polzovatsya-anchorvaultcoin-poshagovaya-en
group: kak-polzovatsya-anchorvaultcoin-poshagovaya
---

If you have ever worried about losing access to your crypto — a lost phone, a stolen seed phrase or a simple mistake — this guide is for you. AnchorVaultCoin is a non-custodial vault: your money always stays yours, but a withdrawal needs two independent confirmations instead of one. Let's go through it step by step.

**Contents**

1. [AnchorVaultCoin in plain words](#what-is)
2. [How to create a vault — step by step](#create)
3. [How to withdraw](#withdraw)
4. [What to do if you lose your keys](#lost-keys)
5. [Vault levels and fees](#levels)
6. [Independent audit](#audit)
7. [FAQ](#faq)

![How to use AnchorVaultCoin](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/kak-polzovatsya-anchorvaultcoin-poshagovaya.jpg)
*How to use AnchorVaultCoin*

## AnchorVaultCoin in plain words {#what-is}

A regular crypto wallet works like this: one key (the seed phrase) gives full control over the money. Steal the phrase and you steal everything. This is the main cause of most crypto thefts.

AnchorVaultCoin works differently. Your funds sit in a personal "vault" inside a smart contract, and every operation — withdrawal, transfer, settings change — needs a signature from a separate authorization key that is not your wallet. Even if your seed phrase leaks, an attacker cannot withdraw to their own address: they simply do not have the second key.

## How to create a vault — step by step {#create}

1. **Connect your wallet** — MetaMask or similar, as with any DeFi service.
2. **Open a new vault.** Choose a level: SAFE, VAULT or FORTRESS — they differ in fee and time lock (see [below](#levels)).
3. **Set an emergency (backup) address.** Funds go there in the worst case. It can only be changed after a 7-day delay, which protects against a silent swap.
4. **Deposit funds.** ERC-20 tokens added to the contract are supported: USDT, USDC, WETH, DAI, ANCR and others.

## How to withdraw {#withdraw}

A regular withdrawal is signed with the main authorization key (Main) — an everyday operation with the minimum 0.5% fee. You can also hand a vault to another address: by quick transfer (immediately; the recipient must have set their own emergency address) or by secure transfer — the recipient confirms it within 48 hours, otherwise the funds can be reclaimed.

## What to do if you lose your keys {#lost-keys}

This is the most common fear among crypto users — and the emergency exit was built exactly for it.

If only the main key is lost, rotate both keys with a signature from the Recovery key: the funds stay in the vault.

If both keys are lost, there is the **panic withdrawal (panicWithdraw)**. It needs no key signatures, but two limits keep it safe:

- funds go only to the emergency address you set in advance — never to whoever called the function;
- a 20% fee is charged — the price of an exit that works without signatures.

So even if an attacker controls your main wallet (but has no authorization keys), the most they can do is send your funds to your own emergency address. They cannot steal them.

More: [recovery and emergency address](https://anchorvaultcoin.com/en/recovery/).

## Vault levels and fees {#levels}

| Level | Deposit fee | Withdrawal lock |
|---|---|---|
| SAFE | 0.5% | none |
| VAULT | 1.5% | up to 72 hours |
| FORTRESS | 2% | up to 168 hours |

**All operations and their cost**

| Operation | Fee | Who signs | Where funds go |
|---|---|---|---|
| Regular withdrawal | 0.5% | main key | any address |
| Quick vault transfer | 0.5% | main key | new owner |
| Secure vault transfer | 0.5% | main key + recipient confirmation | new owner |
| Early close | 5% | recovery key | owner |
| Return to emergency address | 10% | recovery key | emergency address |
| Emergency withdrawal | 15% | recovery key | any address |
| Panic withdrawal | 20% | none | emergency address only |

## Independent audit {#audit}

The smart contract was audited by Hexens. The audit was completed on 2026-08-10: no critical or high issues, 2 medium issues fixed and the fixes verified by Hexens. [Hexens report (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf).

An audit reduces risk but does not guarantee the absence of bugs.

## FAQ {#faq}

**Is it non-custodial?**
Yes. Only the owner controls a vault through their authorization keys. The project's Creator has no access to other people's funds — this is built into the contract, not just a promise.

**What if I lose both keys at once?**
That is what the panic withdrawal is for — funds do not burn or stay locked forever; they go to your emergency address (20% fee).

**Can I deposit tokens other than ANCR?**
Yes: USDT, USDC, WETH, DAI and other added ERC-20 tokens. ANCR is not required to open a vault.

**What about Bitcoin and Litecoin?**
Yes, in the desktop app as a separate module: [Bitcoin Vault](https://anchorvaultcoin.com/en/bitcoin-vault/), [Litecoin Vault](https://anchorvaultcoin.com/en/litecoin-vault/).

## Read next

- [How to Use a Crypto Safe: 3 Addresses and Three Levels of Protection](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/kak-polzovatsya-kriptoseyfom-3-adresa-i-tri-en.html)
- [What happens if your private key or seed phrase gets stolen](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/chto-proizoydet-esli-ukrali-privatnyy-klyuch-ili-en.html)
- [The seed phrase was stolen: what happens next](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/ukrali-sid-frazu-chto-proishodit-dalshe-i-pochemu-en.html)
- [Address poisoning: how a copy-paste cost $50 million](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/otravlenie-adresa-en.html)
- [Security: how the two keys work](https://anchorvaultcoin.com/en/security/)
- [AnchorVaultCoin FAQ](https://anchorvaultcoin.com/en/faq/)

Website: [anchorvaultcoin.com](https://anchorvaultcoin.com/?lang=en) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin)
