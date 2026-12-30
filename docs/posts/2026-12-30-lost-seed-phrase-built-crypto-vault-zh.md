---
title: 丢失助记词之后，我做了一个加密保险库
description: 我弄丢了没有备份的助记词，于是做了一个支持以太坊、比特币和莱特币的加密保险库。它能做什么、不能做什么，以及如何保管助记词。
date: 2026-12-30
lang: zh
slug: lost-seed-phrase-built-crypto-vault-zh
group: lost-seed-phrase-built-crypto-vault
---

![丢失助记词之后，我做了一个加密保险库](https://blog.anchorvaultcoin.com/img/lost-seed-phrase-built-crypto-vault.jpg)

2025 年，我弄丢了助记词。没有备份。那个钱包永远找不回来了，也没有人可以求助：自托管钱包没有能帮您恢复访问的客服。

我叫 Vitaliy Sokolov，是 AnchorVaultCoin 的开发者。这篇文章讲的是，这次损失怎样变成了一个加密保险库，它能做什么，又做不到什么。

<div style="position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;margin:22px 0"><iframe src="https://www.youtube-nocookie.com/embed/0P05A9-CeeU" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="丢失助记词之后，我做了一个加密保险库"></iframe></div>

<script type="application/ld+json">{"@context": "https://schema.org", "@type": "VideoObject", "name": "Ethereum wallet hacked: can the thief empty your vault?", "description": "The whole path of an Ethereum vault on a test network: emergency address, two keys, withdrawal, changing keys, and losing both.", "thumbnailUrl": "https://blog.anchorvaultcoin.com/img/lost-seed-phrase-built-crypto-vault.jpg", "uploadDate": "2026-12-29T10:45:00+03:00", "duration": "PT4M14S", "embedUrl": "https://www.youtube-nocookie.com/embed/0P05A9-CeeU"}</script>

## 丢失助记词意味着什么

助记词是 12 或 24 个单词，钱包的所有密钥都由它生成。如果设备坏了，而这些词没有写下来，钱包就无法恢复。您仍然能在链上看到币，却没有东西可以用来签署转账。

反过来也一样。谁看到了助记词，谁就是主人。他不需要您的手机，也不需要您的同意。

最让我在意的是，这一切竟然这么容易发生。银行在转走我所有的钱之前，至少会问一句。我的钱包从来没有问过。

## 首先是以太坊保险库

我开始做自己想要的东西。最初的想法很简单：存款应该有自己的密钥，与日常使用的钱包分开。

于是有了由智能合约运行的保险库。币存放在里面，常规提款需要保险库主密钥的签名。小偷即使进了钱包，没有这把密钥也无法完成常规提款。此外还有备用密钥，以及您事先设置的紧急地址。

合约自 2026 年 8 月 14 日起在以太坊上运行，上线前由 Hexens 审计。

## 然后是比特币和莱特币

比特币上没有这样的合约，所以那里的保险库工作方式不同。每次提款分两步进行，并等待 1、3 或 7 天。只要电脑或手机上的应用在运行，它就会监视保险库，并取消不是您发起的提款。

这一部分还没有经过外部审计，所以请先从小额开始。

最难的不是把小偷挡在门外，而是保证主人不会把自己锁在门外。

## 这个保险库能在 2025 年救我吗

说实话，单靠它不行。在以太坊上，保险库的每个操作都要通过您的钱包。如果钱包的助记词丢了，而钱包又没有在任何设备上打开，保险库也帮不上忙。

所以第一条规则还是老规则：

- 把助记词写在纸上或刻在金属上，两份副本放在不同的地方；
- 不要拍照，也不要在网站上输入；
- 在一切平静的时候，用副本恢复一次钱包。只有这样才能确定副本是对的。

保险库应对的是另一种灾难：陌生人知道了您的钱包助记词，但您的存款由另一把密钥保护。

## 还需要知道什么

- **七天。** 如果陌生人进了您的以太坊钱包，而您七天内什么都不做，他就可以更改紧急地址并取走币。保险库为您争取时间，但您必须利用它。
- **费用。** 常规提款费用为 0.5%。以太坊上的紧急方式费用为 5% 到 20%，取决于您需要哪一种。比特币和莱特币保险库的紧急转账费用为 10%。
- **密钥只在您手中。** 我看不到它们，也无法恢复它们。

您可以在测试网上亲自尝试，不需要真钱：[anchorvaultcoin.com/test.html](https://anchorvaultcoin.com/test.html)

您更害怕哪一种：有人掏空您的钱包，还是您把自己永远锁在外面？

