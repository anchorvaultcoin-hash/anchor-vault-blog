---
title: 多签没能保住 15 亿美元：Bybit 和 WazirX 的签名者如何"盲签"
description: 解析 Bybit（2025）和 WazirX（2024）被盗事件：被篡改的多签界面、硬件钱包上的盲签，以及哪些机制可以限制这类损失。
date: 2026-12-16
lang: zh
slug: bybit-wazirx-multisig-vslepuyu-zh
group: bybit-wazirx-multisig-vslepuyu
---

![多签没能保住 15 亿美元：Bybit 和 WazirX 的签名者如何"盲签"](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/bybit-wazirx-multisig-vslepuyu.jpg)

2025 年 2 月 21 日，Bybit 在一笔交易中被盗约 14.6 亿美元的 ETH——当时史上最大的盗窃案。半年前的 2024 年 7 月 18 日，WazirX 以类似方式损失了 2.35 亿美元。两起事件的手法相同，而且比任何智能合约漏洞都更可怕。

**Bybit 事件经过：**

- 攻击者没有直接攻击 Bybit，而是入侵了 Safe{Wallet} 一名开发者的电脑——Bybit 正是通过这项服务管理冷多签钱包
- 恶意代码被注入 Safe 界面，只针对 Bybit 的钱包触发。其他用户看到的是正常界面
- 攻击当天，Bybit 进行一次从冷钱包到热钱包的例行转账。界面向签名者显示的正是这笔转账，但上链的却是另一笔交易——更改钱包逻辑，把完全控制权交给了攻击者
- 签名者在硬件钱包上确认了这笔交易，却看不到它的真实含义
- 盗窃发生后不久，恶意代码被从 Safe 中移除。此次攻击被归因于朝鲜 Lazarus Group

WazirX 也是同样的剧本：6 人多签（交易所 5 人、托管方 Liminal 1 人）、硬件钱包、地址白名单。但签名者在界面上看到的是一回事，签下的却是另一回事。

**比金额更重要的结论：**

多签能防止单把密钥被盗。但如果所有签名者都看着同一个被篡改的界面，他们就会签下同一个谎言。而处于盲签模式的硬件钱包确认的只是字节，而不是含义。

**如何防范这类攻击。** 在 AnchorVaultCoin 中取款需要你的钱包签名加上一把独立的 Main 密钥。如果密钥存放在不同设备上，被感染的笔记本只能让攻击者拿到一把密钥——而一把密钥不足以把资金转到他人地址。即使主钱包被攻破，也可以用 Recovery 密钥把金库转移到安全地址；应急地址无法被快速替换——更改需要等待 7 天，并且可以取消。

零风险试用：应用内提供 Sepolia 测试网上的训练模式——创建金库，用测试币体验取款。请只从官方网站下载：anchorvaultcoin.com

**资料来源：**

- [Cyfrin: Bybit exploit analysis](https://www.cyfrin.io/blog/safe-wallet-hack-bybit-exploit)
- [Communications of the ACM: Behind the Bybit theft](https://cacm.acm.org/news/behind-the-bybit-crypto-theft/)
- [Wikipedia: 2024 WazirX hack](https://en.wikipedia.org/wiki/2024_WazirX_hack)

---

**AnchorVaultCoin：** [官网](https://anchorvaultcoin.com/) · [Hexens 审计报告 (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf) · [Etherscan 合约](https://etherscan.io/address/0xAc362D7bFCe7a4475873C37A0A96F2CE5C00E929#code) · [视频介绍](https://youtu.be/pwXZdISSNao) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin) · [Discord](https://discord.gg/ydKjw4pAwH)
