---
title: 最新动态：仪表盘支持 WalletConnect，开放免费测试
description: AnchorVaultCoin 网页仪表盘现已支持 WalletConnect——通过二维码连接手机钱包。已开放测试网免费测试：带代币水龙头的 Sepolia、Bitcoin signet 和 Litecoin testnet4。
date: 2026-12-07
lang: zh
slug: chto-novogo-walletconnect-testy-zh
group: chto-novogo-walletconnect-testy
---

简要介绍 AnchorVaultCoin 近期新增的内容，以及目前已经可以使用的功能。

**网页仪表盘支持 WalletConnect**

仪表盘（anchorvaultcoin.com/pulse.html）现在有两种连接钱包的方式：浏览器扩展（MetaMask、Rabby、Coinbase Wallet 等）或 WalletConnect——通过二维码连接手机钱包。仪表盘依然不会创建或保存任何密钥：每一项操作都在您自己的钱包中签名。

关于 WalletConnect 需要了解：

- 它通过第三方中继服务器工作——仪表盘会明确提示这一点；
- 该库托管在网站本身，只有在您选择 WalletConnect 时才会加载；
- 项目 ID 是公开的，并限定在 anchorvaultcoin.com 域名。

**免费测试——无需真实资金**

页面 anchorvaultcoin.com/test.html 汇集了从零开始测试所需的一切：

- 以太坊 Sepolia 测试网演示，并提供测试 ANCR 代币水龙头；
- 应用中保险箱使用的 Bitcoin signet 和 Litecoin testnet4（训练模式）；
- 分步说明和反馈入口。

如果遇到问题或有不明白的地方，请在 GitHub（项目的 issues）、Discord 或 Telegram 告诉我们。

**目前已有的功能**

- 以太坊主网上的保险箱；已通过 Hexens 审计，源代码已在 Etherscan 验证。
- Windows、macOS、Linux 和 Android 应用中的比特币与莱特币保险箱：分两步提款并有等待期，监控程序会取消他人发起的提款，更新经过签名。BTC 和 LTC 保险箱尚未经过外部审计——启动期间设有存款限额。
- 支持俄语、英语和中文的网页仪表盘。
- 俄语和英语视频介绍。

**简而言之**

- 测试请使用测试网，不要存入大额资金。
- 只从 anchorvaultcoin.com 下载应用。
- 管理员绝不会主动私信，也绝不会索要助记词。

网站：https://anchorvaultcoin.com
测试：https://anchorvaultcoin.com/test.html
