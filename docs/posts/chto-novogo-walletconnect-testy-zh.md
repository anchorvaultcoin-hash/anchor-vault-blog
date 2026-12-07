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

**我们如何测试**

测试在我们自己的节点和本地测试网络上进行——没有使用真实资金。

*以太坊合约*（`forge test`，Foundry）：7 个测试集共 370 项测试，0 项失败。其中包括攻击检查：重放他人签名、错误签名、重复发放欢迎奖励。另有 5 条不变量用随机调用检验（每条 128,000 次调用），无一被违反。最重要的是偿付能力：合约余额始终不低于其对用户的欠款。

![forge test 结果：370 项测试通过，0 项失败](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/tests-ethereum-forge-2026-11-23.png)

*比特币和莱特币保险箱*（桌面应用引擎，本地 regtest 网络）：2,034 项模块检查；保险箱完整流程比特币和莱特币均为 23/23，各类地址的签名检查 10/10。其中一个场景是“他人发起提款——监控程序自行取消”：监控程序发现未经许可的提款，自行发布预先签好的取消交易，资金回到保险箱。

![比特币和莱特币测试结果：2,034 项检查，保险箱完整流程 23/23](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/tests-btc-ltc-regtest-2026-11-23.png)

应用 1.3.2 版：1,156 项检查 + 应用自身运行环境中的 435 项检查 + 35 项 Android 测试，0 项失败。

以太坊合约已通过 Hexens 的外部审计。比特币和莱特币保险箱尚未进行外部审计，但已经过全面测试：数千项自动化检查、比特币和莱特币保险箱的完整流程、干预场景（他人发起的提款、监控程序取消）、各类地址的签名检查，以及各平台应用本身的测试。现在再加上真人的实际检验——测试网免费测试，在动用真实资金之前发现问题。

**简而言之**

- 测试请使用测试网，不要存入大额资金。
- 只从 anchorvaultcoin.com 下载应用。
- 管理员绝不会主动私信，也绝不会索要助记词。

网站：https://anchorvaultcoin.com
测试：https://anchorvaultcoin.com/test.html
