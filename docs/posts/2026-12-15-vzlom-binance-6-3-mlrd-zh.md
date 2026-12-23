---
title: Binance 63 亿美元被盗：密码学守住了，授权层没有
description: 解析 2026 年 10 月 29 日 Binance 被盗事件：攻击者如何通过虚假面试和受感染的电脑进入签名系统，以及为什么不应让单一授权点决定一切。
date: 2026-12-15
lang: zh
slug: vzlom-binance-6-3-mlrd-zh
group: vzlom-binance-6-3-mlrd
---

![Binance 63 亿美元被盗：密码学守住了，授权层没有](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/vzlom-binance-6-3-mlrd.jpg)

10 月 29 日，约 63 亿美元从 Binance 十条网络上的热钱包被转走。11 月 3 日交易所发布了事后报告——其中没有任何破解密码学的内容。Binance 没有发现私钥泄露的迹象。

**事件经过（根据事后报告和分析）：**

- 6 月：一名工程师安装了被篡改的开发包——攻击者获得了第一个立足点，并摸清了谁负责什么
- 9 月：另一名工程师收到虚假的工作邀请。"HR"使用真实照片、进行视频面试，最后发来带有恶意代码的"测试任务"
- 10 月：攻击者通过受感染的电脑进入同事的机器，并拿到了部署访问令牌
- 10 月 29 日：凭借这一权限，他进入了负责签署提款的服务——资金以 Binance 自身系统的名义被转走

密钥采用 MPC 方案保管，任何人都不持有完整私钥。但这没有起作用：攻击者控制的不是密钥，而是负责签名的系统。FBI 将此次攻击归因于朝鲜黑客组织 TraderTraitor。Binance 表示将用自有资金弥补损失。

**比金额更重要的结论：**

密码学守住了，授权层没有。这不仅关乎交易所：如果你的全部资金都能通过一台设备或一组密钥动用，那么这一点被攻破就意味着失去一切。

**如何从架构上堵住这类漏洞。** 在非托管金库中，取款需要两个独立的签名。如果密钥存放在不同设备上，一台被感染的笔记本本身无法让攻击者得逞：仅凭一把密钥，无法把资金转到他人地址。AnchorVaultCoin 正是这样设计的：资金在智能合约中，密钥在你手里。即使主钱包被攻破，也可以用 Recovery 密钥把金库转移到安全位置；应急地址无法被快速替换——更改需要等待 7 天，并且可以取消。

零风险试用：应用内提供 Sepolia 测试网上的训练模式——创建金库，用测试币体验取款。请只从官方网站下载：anchorvaultcoin.com

**资料来源：**

- [Binance post-mortem](https://www.binance.com/square/post/384314395829022)
- [Cointelegraph 报道](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack)

---

**AnchorVaultCoin：** [官网](https://anchorvaultcoin.com/) · [Hexens 审计报告 (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf) · [Etherscan 合约](https://etherscan.io/address/0xAc362D7bFCe7a4475873C37A0A96F2CE5C00E929#code) · [视频介绍](https://youtu.be/pwXZdISSNao) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin) · [Discord](https://discord.gg/ydKjw4pAwH)
