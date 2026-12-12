---
title: 如何使用 AnchorVaultCoin：开设保险库、存入、提取，以及丢失密钥怎么办
description: AnchorVaultCoin 分步指南：如何开设保险库、存入和提取资金，丢失密钥时怎么办——极速提取、紧急地址与防盗保护。
date: 2026-08-02
lang: zh
slug: kak-polzovatsya-anchorvaultcoin-poshagovaya-zh
group: kak-polzovatsya-anchorvaultcoin-poshagovaya
---

如果你曾担心失去对加密资产的访问——手机丢失、助记词被盗或一个简单的失误——这篇指南就是为你准备的。AnchorVaultCoin 是非托管保险库：资金始终属于你，但提取需要两个独立确认，而不是一个。下面一步步说明。

**目录**

1. [一句话了解 AnchorVaultCoin](#what-is)
2. [如何开设保险库](#create)
3. [如何提取](#withdraw)
4. [丢失密钥怎么办](#lost-keys)
5. [保险库等级与手续费](#levels)
6. [独立审计](#audit)
7. [常见问题](#faq)

![如何使用 AnchorVaultCoin](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/img/kak-polzovatsya-anchorvaultcoin-poshagovaya.jpg)
*如何使用 AnchorVaultCoin*

## 一句话了解 AnchorVaultCoin {#what-is}

普通加密钱包的逻辑是：一把钥匙（助记词）= 完全控制资金。助记词被盗，一切都被盗。这是大多数加密资产被盗的主要原因。

AnchorVaultCoin 不同。你的资金存放在智能合约中的个人“保险库”里，任何操作——提取、转让、修改设置——都需要独立授权密钥的签名，而这把密钥不是你的钱包。即使助记词泄露，攻击者也无法把钱提到自己的地址：他没有第二把密钥。

## 如何开设保险库 {#create}

1. **连接钱包**——MetaMask 或类似钱包，和使用任何 DeFi 服务一样。
2. **开设新保险库。** 选择等级：SAFE、VAULT 或 FORTRESS——手续费和时间锁不同（见[下文](#levels)）。
3. **设置紧急（备用）地址。** 最坏情况下资金会转到这里。更换需等待 7 天，防止被悄悄替换。
4. **存入资金。** 支持合约中已添加的 ERC-20 代币：USDT、USDC、WETH、DAI、ANCR 等。

## 如何提取 {#withdraw}

普通提取由主授权密钥（Main）签名——日常操作，最低手续费 0.5%。也可以把保险库转给其他地址：快速转让（立即生效，接收方需事先设置自己的紧急地址）或安全转让——接收方需在 48 小时内确认，否则可收回资金。

## 丢失密钥怎么办 {#lost-keys}

这是加密用户最常见的担忧——紧急出口正是为此设计的。

如果只丢失了主密钥，用 Recovery 密钥签名更换两把密钥：资金留在保险库中。

如果两把密钥都丢失，可以使用**极速提取（panicWithdraw）**。它不需要密钥签名，但有两个限制保证安全：

- 资金只会转到你事先设置的紧急地址——绝不会转到调用者的地址；
- 收取 20% 手续费——这是无需签名的出口的代价。

因此，即使攻击者控制了你的主钱包（但没有授权密钥），他最多只能把你的资金转到你自己的紧急地址，无法盗走。

更多：[恢复与紧急地址](https://anchorvaultcoin.com/zh/recovery/)。

## 保险库等级与手续费 {#levels}

| 等级 | 存入手续费 | 提取锁定 |
|---|---|---|
| SAFE | 0.5% | 无 |
| VAULT | 1.5% | 最长 72 小时 |
| FORTRESS | 2% | 最长 168 小时 |

**所有操作及费用**

| 操作 | 手续费 | 签名者 | 资金去向 |
|---|---|---|---|
| 普通提取 | 0.5% | 主密钥 | 任意地址 |
| 快速转让保险库 | 0.5% | 主密钥 | 新所有者 |
| 安全转让保险库 | 0.5% | 主密钥 + 接收方确认 | 新所有者 |
| 提前关闭 | 5% | Recovery 密钥 | 所有者 |
| 退回紧急地址 | 10% | Recovery 密钥 | 紧急地址 |
| 紧急提取 | 15% | Recovery 密钥 | 任意地址 |
| 极速提取 | 20% | 无需签名 | 仅紧急地址 |

## 独立审计 {#audit}

智能合约由 Hexens 审计，于 2026-08-10 完成：无严重和高危问题，2 个中危问题已修复并经 Hexens 复核。[Hexens 报告 (PDF)](https://anchorvaultcoin.com/hexens-audit-anchorvaultcoin-2026-08-10.pdf)。

审计能降低风险，但不能保证完全没有错误。

## 常见问题 {#faq}

**这是非托管的吗？**
是的。只有所有者能通过自己的授权密钥管理保险库。项目 Creator 无法访问他人资金——这写在合约里，而不只是承诺。

**如果两把密钥同时丢失？**
这正是极速提取的用途——资金不会消失，也不会被永久锁定，而是转到你的紧急地址（手续费 20%）。

**可以存入 ANCR 以外的代币吗？**
可以：USDT、USDC、WETH、DAI 以及其他已添加的 ERC-20 代币。开设保险库不需要 ANCR。

**比特币和莱特币呢？**
支持，在桌面应用中作为独立模块：[比特币保险库](https://anchorvaultcoin.com/zh/bitcoin-vault/)、[莱特币保险库](https://anchorvaultcoin.com/zh/litecoin-vault/)。

## 延伸阅读

- [如何用好加密金库：3个地址，3层防护](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/kak-polzovatsya-kriptoseyfom-3-adresa-i-tri-zh.html)
- [如果私钥或助记词被盗，会发生什么？](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/chto-proizoydet-esli-ukrali-privatnyy-klyuch-ili-zh.html)
- [助记词被盗后：接下来会发生什么](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/ukrali-sid-frazu-chto-proishodit-dalshe-i-pochemu-zh.html)
- [地址投毒：复制粘贴如何损失5000万美元](https://anchorvaultcoin-hash.github.io/anchor-vault-blog/otravlenie-adresa-zh.html)
- [安全：双密钥如何工作](https://anchorvaultcoin.com/zh/security/)
- [AnchorVaultCoin 常见问题](https://anchorvaultcoin.com/zh/faq/)

官网：[anchorvaultcoin.com](https://anchorvaultcoin.com/?lang=zh) · [Telegram](https://t.me/AnchorVaultCoin) · [X](https://x.com/Anchorvaultcoin)
