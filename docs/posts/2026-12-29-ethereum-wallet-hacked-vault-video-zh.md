---
title: 以太坊钱包被盗：黑客能拿走保险库里的钱吗？（视频）
description: 黑客进了您的以太坊钱包，保险库里的钱会怎样？4 分钟视频演示全过程：紧急地址、两把密钥、常规提款、更换密钥，以及两把密钥都丢失的情况。
date: 2026-12-29
lang: zh
slug: ethereum-wallet-hacked-vault-video-zh
group: ethereum-wallet-hacked-vault-video
---

![以太坊钱包被盗：黑客能拿走保险库里的钱吗？（视频）](https://blog.anchorvaultcoin.com/img/ethereum-wallet-hacked-vault-video.jpg)

设想一下：陌生人进了您的以太坊钱包。助记词在他手里，钱包里的东西一分钟就能转走。那么，您事先放进保险库的钱会怎样？

用文字解释我试过。直接演示更清楚，所以我把全过程录成了视频。视频使用测试网络，里面的代币没有任何价值。配音和字幕为英文。

<div style="position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;margin:22px 0"><iframe src="https://www.youtube-nocookie.com/embed/0P05A9-CeeU" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="以太坊钱包被盗：黑客能拿走保险库里的钱吗？（视频）"></iframe></div>

<script type="application/ld+json">{"@context": "https://schema.org", "@type": "VideoObject", "name": "以太坊钱包被盗：黑客能拿走保险库里的钱吗？（视频）", "description": "黑客进了您的以太坊钱包，保险库里的钱会怎样？4 分钟视频演示全过程：紧急地址、两把密钥、常规提款、更换密钥，以及两把密钥都丢失的情况。", "thumbnailUrl": "https://blog.anchorvaultcoin.com/img/ethereum-wallet-hacked-vault-video.jpg", "uploadDate": "2026-12-29T10:45:00+03:00", "duration": "PT4M14S", "embedUrl": "https://www.youtube-nocookie.com/embed/0P05A9-CeeU"}</script>

## 为什么钱包进得去，保险库进不去

钱包只靠一组助记词打开。谁知道它，谁就能支配里面的钱。

保险库的条件不同。常规提款光进入钱包还不够，还需要主密钥的签名，而主密钥是单独存放的。视频 1:44 处，黑客看到保险库，输入金额，点击提款。没有这个签名，什么也不会发生。就算绕过页面，网络上的合约同样会拒绝。

## 视频内容与时间

| 时间 | 内容 | 要点 |
|---|---|---|
| 0:17 | 设置紧急地址 | 这是您的另一个钱包，出事时的备用出口 |
| 0:44 | 用两把密钥开设保险库 | 主密钥用于常规提款，备用密钥用于紧急情况 |
| 1:22 | 继续存入 | 不需要密钥签名：钱是往里走的 |
| 1:44 | 黑客尝试提款 | 没有主密钥，提款不成功 |
| 2:05 | 常规提款 | 手续费 0.5% |
| 2:33 | 更换两把密钥 | 由备用密钥签名，旧密钥立即失效 |
| 3:01 | 把保险库转给别人 | 对方用自己的密钥接收 |
| 3:50 | 两把密钥都丢了 | 资金转到紧急地址，手续费 20% |

## 密钥从哪里来

这一点容易混淆，所以单独说明。浏览器里的页面不会创建密钥，也看不到密钥。这里的密钥就是您自己钱包里的一个单独账户。您自己创建它，最好在另一台设备上，只把地址告诉页面。签名由您的钱包完成。

由此得出一条简单的规则：如果两把密钥和钱包都在同一部手机里，就等于没有单独的锁。

## 保护到哪里为止

它不是永久的，我宁可直说。进入您钱包的陌生人可以申请更换紧急地址。合约会让他等待 7 天。如果这段时间您什么都没发现，他就能把钱转到自己的地址。

所以请养成两个习惯。每隔几天看一眼保险库。如果看到不是您发起的申请，不要争夺钱包，马上把钱提到新的地址：主密钥在您手里，不在他手里。

## 自己试一试

[练习页面](https://anchorvaultcoin.com/pulse-demo.html)使用与视频相同的测试网络。不需要真钱，测试代币免费。趁平静的时候走一遍，真出事那天就不用现学。

视频里哪一步没看懂？写信告诉我，我会单独录一段。

