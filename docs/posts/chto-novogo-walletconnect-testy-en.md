---
title: What's new: WalletConnect in the dashboard and free testing
description: The AnchorVaultCoin web dashboard now supports WalletConnect — a phone wallet by QR code. Free testing is open on test networks: Sepolia with a token faucet, Bitcoin signet and Litecoin testnet4.
date: 2026-12-07
lang: en
slug: chto-novogo-walletconnect-testy-en
group: chto-novogo-walletconnect-testy
---

A short summary of what has been added to AnchorVaultCoin recently, and what already works.

**WalletConnect in the web dashboard**

The dashboard (anchorvaultcoin.com/pulse.html) now offers two ways to connect a wallet: a browser extension (MetaMask, Rabby, Coinbase Wallet and others) or WalletConnect — a phone wallet by QR code. The dashboard still never creates or stores keys: every operation is signed in your own wallet.

What to know about WalletConnect:

- it works through a third-party relay server — the dashboard says so openly;
- the library is hosted on the site itself and loaded only when you choose WalletConnect;
- the project ID is public and restricted to the anchorvaultcoin.com domain.

**Free testing — no real money**

The page anchorvaultcoin.com/test.html has everything for testing from scratch:

- a demo on the Ethereum Sepolia test network with a faucet for test ANCR tokens;
- Bitcoin signet and Litecoin testnet4 for the app's vaults (training mode);
- step-by-step instructions and a place for feedback.

If something breaks or is unclear, tell us on GitHub (the project's issues) or in Discord and Telegram.

**What is live**

- The Ethereum vault on mainnet; audited by Hexens, source verified on Etherscan.
- Bitcoin and Litecoin vaults in the apps for Windows, macOS, Linux and Android: two-step withdrawals with a waiting period, a watcher that cancels someone else's withdrawal, signed updates. The BTC and LTC vaults have not had an external audit yet — a deposit limit applies during launch.
- The web dashboard in Russian, English and Chinese.
- Video reviews in Russian and English.

**How we tested**

Tests ran on our own nodes and local test networks — no real money was used.

*Ethereum contract* (`forge test`, Foundry): 370 tests in 7 suites, 0 failed. They include attack checks: replaying someone else's signature, a bad signature, paying the welcome bonus twice. Separately, 5 invariants are checked with random calls (128,000 calls each), and none was violated. The main one is solvency: the contract balance is always at least what it owes to users.

![forge test result: 370 tests passed, 0 failed](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/tests-ethereum-forge-2026-11-23.png)

*Bitcoin and Litecoin vaults* (the desktop app engine, local regtest network): 2,034 module checks, the full vault cycle — 23 of 23 for both Bitcoin and Litecoin, signature checks for all address types — 10 of 10. One scenario is "a stranger's withdrawal — the watcher cancels it itself": the watcher sees a withdrawal without permission, publishes a pre-signed cancellation on its own, and the coins return to the vault.

![Bitcoin and Litecoin test result: 2,034 checks, full vault cycle 23/23](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/tests-btc-ltc-regtest-2026-11-23.png)

App version 1.3.2: 1,156 checks + 435 checks in the app's own runtime + 35 Android tests, 0 failed.

The Ethereum contract has passed an external audit by Hexens. The Bitcoin and Litecoin vaults have not had an external audit yet, but they are tested in full: thousands of automated checks, the full vault cycle on Bitcoin and Litecoin, intervention scenarios (a stranger's withdrawal, cancellation by the watcher), signature checks for all address types, and tests of the apps themselves on every platform. Now live checking by people is added — free testing on test networks, so mistakes are found before real money is involved.

**In short**

- Use test networks for testing and do not put significant funds in.
- Download the apps only from anchorvaultcoin.com.
- Admins never DM first and never ask for your seed phrase.

Website: https://anchorvaultcoin.com
Tests: https://anchorvaultcoin.com/test.html
