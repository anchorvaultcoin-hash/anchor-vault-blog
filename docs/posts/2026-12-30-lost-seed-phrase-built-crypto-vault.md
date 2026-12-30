---
title: I lost my seed phrase in 2025, so I built a crypto vault
description: I lost a seed phrase with no backup. How that turned into a crypto vault for Ethereum, Bitcoin and Litecoin, what it can and cannot do, and how to keep yours safe.
date: 2026-12-30
lang: en
slug: lost-seed-phrase-built-crypto-vault
group: lost-seed-phrase-built-crypto-vault
---

![I lost my seed phrase in 2025, so I built a crypto vault](https://blog.anchorvaultcoin.com/img/lost-seed-phrase-built-crypto-vault.jpg)

In 2025, I lost my seed phrase. There was no backup. The wallet was gone for good, and there was nobody to call: a self-custody wallet has no support desk that can give you access back.

My name is Vitaliy Sokolov, and I built AnchorVaultCoin. This is how that loss turned into a crypto vault, what the vault can do, and what it can't.

<div style="position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;margin:22px 0"><iframe src="https://www.youtube-nocookie.com/embed/0P05A9-CeeU" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="I lost my seed phrase in 2025, so I built a crypto vault"></iframe></div>

<script type="application/ld+json">{"@context": "https://schema.org", "@type": "VideoObject", "name": "Ethereum wallet hacked: can the thief empty your vault?", "description": "The whole path of an Ethereum vault on a test network: emergency address, two keys, withdrawal, changing keys, and losing both.", "thumbnailUrl": "https://blog.anchorvaultcoin.com/img/lost-seed-phrase-built-crypto-vault.jpg", "uploadDate": "2026-12-29T10:45:00+03:00", "duration": "PT4M14S", "embedUrl": "https://www.youtube-nocookie.com/embed/0P05A9-CeeU"}</script>

## What losing a seed phrase means

A seed phrase is the 12 or 24 words your wallet derives all its keys from. If the device breaks and the words aren't written down, the wallet can't be restored. You can still see the coins on the network, but you have nothing to sign a transfer with.

It works the other way too. Whoever reads the phrase becomes the owner. They don't need your phone or your permission.

What bothered me most was how little it takes. My bank would at least ask a question before sending out everything I have. My wallet never did.

## First, a vault for Ethereum

I started building the thing I wanted to have. The first idea was simple: savings should have their own key, separate from the wallet you use every day.

That became a vault run by a smart contract. The coins sit inside, and a normal withdrawal needs a signature from the vault's main key. A thief inside the wallet can't make a normal withdrawal without it. There is also a backup key, and an emergency address you set in advance.

The contract has been live on Ethereum since 14 August 2026. Hexens audited it before launch.

## Then Bitcoin and Litecoin

Bitcoin has no contracts of that kind, so the vault works differently there. Every withdrawal takes two steps and waits 1, 3 or 7 days. While the app is running on your computer or phone, it watches the vault and cancels a withdrawal you didn't start.

This part hasn't had an outside audit yet, so start with small amounts.

The hardest part wasn't keeping a thief out. It was making sure the owner doesn't get locked out.

## Would this vault have saved me in 2025?

Honestly, not on its own. On Ethereum, every action with the vault goes through your wallet. If the wallet's phrase is gone and the wallet isn't open anywhere, the vault can't help.

So the first rule is still the old one:

- write the phrase down on paper or metal, and keep two copies in different places;
- don't photograph it, and don't type it into websites;
- restore the wallet from your copy once, on a calm day. It's the only way to know the copy is right.

The vault covers a different disaster: a stranger learns your wallet phrase, but your savings sit behind a separate key.

## What else you should know

- **Seven days.** If a stranger is in your Ethereum wallet and you do nothing for seven days, they can change the emergency address and take the coins. The vault buys you time. You still have to use it.
- **Fees.** A normal withdrawal costs 0.5%. Emergency exits on Ethereum cost 5 to 20%, depending on which one you need. An emergency transfer from a Bitcoin or Litecoin vault costs 10%.
- **Only you hold the keys.** I never see them, and I can't restore them.

You can try all of it yourself on a test network, with no real money: [anchorvaultcoin.com/test.html](https://anchorvaultcoin.com/test.html)

What scares you more: someone draining your wallet, or locking yourself out forever?

