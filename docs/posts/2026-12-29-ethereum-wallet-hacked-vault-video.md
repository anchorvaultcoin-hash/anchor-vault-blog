---
title: Ethereum wallet hacked: can the thief empty your vault? (video)
description: A hacker is inside an Ethereum wallet. What happens to the money in the vault? A 4-minute video: emergency address, two keys, normal withdrawal, changing keys, and losing both.
date: 2026-12-29
lang: en
slug: ethereum-wallet-hacked-vault-video
group: ethereum-wallet-hacked-vault-video
---

![Ethereum wallet hacked: can the thief empty your vault? (video)](https://blog.anchorvaultcoin.com/img/ethereum-wallet-hacked-vault-video.jpg)

Picture this: a stranger is inside your Ethereum wallet. They have your phrase, and anything sitting in that wallet can be gone in a minute. So what happens to the money you had already moved into a vault?

I've tried explaining it in words. Showing it is easier, so I filmed the whole path. The video runs on a test network, and the coins in it are worth nothing.

<div style="position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;margin:22px 0"><iframe src="https://www.youtube-nocookie.com/embed/0P05A9-CeeU" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="Ethereum wallet hacked: can the thief empty your vault? (video)"></iframe></div>

<script type="application/ld+json">{"@context": "https://schema.org", "@type": "VideoObject", "name": "Ethereum wallet hacked: can the thief empty your vault? (video)", "description": "A hacker is inside an Ethereum wallet. What happens to the money in the vault? A 4-minute video: emergency address, two keys, normal withdrawal, changing keys, and losing both.", "thumbnailUrl": "https://blog.anchorvaultcoin.com/img/ethereum-wallet-hacked-vault-video.jpg", "uploadDate": "2026-12-29T10:45:00+03:00", "duration": "PT4M14S", "embedUrl": "https://www.youtube-nocookie.com/embed/0P05A9-CeeU"}</script>

## Why they got into the wallet but not the vault

A wallet opens with one phrase. Whoever knows it is in charge of the money.

A vault asks for something else. For a normal withdrawal it isn't enough to be in the wallet. You also need a signature from the main key, and that key is kept separately. At 1:44 the hacker sees the vault, enters an amount and presses withdraw. Without that signature, nothing happens. The contract on the network refuses it too, even if someone goes around the page.

## What's in the video, minute by minute

| Time | What happens | What to know |
|---|---|---|
| 0:17 | Setting the emergency address | Another wallet of yours, a way out if things go wrong |
| 0:44 | Opening a vault with two keys | The main key is for normal withdrawals, the backup key is for emergencies |
| 1:22 | Topping up | No key signature needed: the money is going in |
| 1:44 | The hacker tries to withdraw | Without the main key it doesn't go through |
| 2:05 | A normal withdrawal | The fee is 0.5% |
| 2:33 | Changing both keys | The backup key signs, and the old keys stop working at once |
| 3:01 | Handing the vault to someone else | They accept it with their own keys |
| 3:50 | Both keys are lost | The money goes to the emergency address, the fee is 20% |

## Where the keys come from

This part is easy to mix up, so let me spell it out. The page in the browser doesn't create keys and never sees them. A key here is a separate account in your own wallet. You make it yourself, ideally on another device, and give the page only its address. Your wallet does the signing.

That gives you a simple rule: if both keys live on the same phone as the wallet, you don't have a separate lock.

## Where the protection ends

It doesn't last forever, and I'd rather say so. A stranger in your wallet can ask to change the emergency address. The contract makes them wait 7 days. If you don't notice anything in that time, they can send the money to an address of their own.

So, two habits. Look into your vault every few days. And if you see a request you didn't make, don't fight over the wallet. Move the money out to a new address right away: you have the main key, and they don't.

## Try it yourself

The [training page](https://anchorvaultcoin.com/pulse-demo.html) runs on the same test network as the video. No real money is needed, and the test coins are free. Walk through it once while things are calm, so you won't have to learn it on a bad day.

Which step in the video was unclear? Write to me and I'll film it separately.

