---
title: Bitcoin self-custody: five tests before you trust your setup
description: Freeze, theft, loss, heirs, restore: five questions that show where your bitcoin setup breaks, what each tool really fixes, and a ten-minute drill for the family.
date: 2026-12-29
lang: en
slug: bitcoin-self-custody-four-tests
group: bitcoin-self-custody-four-tests
---

![Bitcoin self-custody: five tests before you trust your setup](https://blog.anchorvaultcoin.com/img/bitcoin-self-custody-four-tests.jpg)

Most self-custody advice ends with "write down your words and hide the paper". That's a start, but it answers only one question out of five.

Here are the five questions I ask about any bitcoin setup, including the one I build myself. You don't need special knowledge for this. You need ten minutes and an honest answer.

## 1. The freeze test

**Can anyone stop you from spending your own coins?**

Josh Guest, who writes The HiFi Bitcoin Letters, says it in one line: "if a team can pause it, the custody was always borrowed." Coins on an exchange fail this test. So does any service where a company has to approve your withdrawal.

Coins under your own keys pass. And this is where most people stop asking.

## 2. The theft test

**Someone takes a photo of your seed phrase tonight. What stops them before morning?**

With an ordinary wallet, nothing does. Bitcoin doesn't know your name. To the network, whoever can sign is you. There is no support desk and no undo button.

A hardware wallet helps a lot, but against a different danger. It keeps the phrase away from your computer, so a virus can't read it. It won't help if a person finds the paper, or if you type the words into a fake page yourself.

## 3. The loss test

**Your home burns down tonight. Can you still spend next week?**

One paper in one drawer fails. So you make a second copy and keep it somewhere else. Good, now you pass.

But look at what just happened to test two: there are now two places where the phrase can be found. **Every extra copy that saves you from loss makes theft easier.** Many setups break right here. People fix one test and never go back to the other.

## 4. The heirs test

**If you're not around, can your family reach the coins? And is it impossible for them to take the coins today?**

These are two questions, and both matter. If nobody knows where the phrase is, the coins disappear with you. If a relative already knows the phrase, that relative already has your bitcoin. They're just being polite about it.

## 5. The restore test

**Have you ever brought the wallet back from the backup alone?**

I asked Josh Guest what was missing here, and this is the answer: can you rebuild the wallet from the backup alone, on a fresh device, with the original out of reach, and see the same balance? A backup that has never been restored is, in Josh's words, "a hope, not a plan".

In Josh's experience, a first drill rarely breaks on the restore itself. It breaks on what the restore exposes. The backup turns out to be incomplete, and most often it's the passphrase that nobody wrote down. Or the instructions only make sense to the person who set everything up, and the family member gets stuck three steps in.

"The drill's real job is finding that out on a calm day," Josh says. "The first one is where the gaps live."

Two things I'd add. Write the passphrase down, but keep it apart from the seed words. And let someone in the family do the restore from your page while you sit next to them and say nothing. Use a separate wallet with a small amount, so nobody sees your real phrase. Wherever they stop and ask, the page has a hole.

## What each tool fixes, and what it doesn't

| Setup | One secret is stolen | One secret is lost | Heirs | The price |
|---|---|---|---|---|
| One phrase on paper | The thief can take everything | Coins are gone if it was the only copy | Only if they could already take everything | None |
| Phrase plus passphrase | Holds, if the passphrase is strong and kept elsewhere | Worse: now you can lose either of two | They need both parts | Nobody can recover a forgotten passphrase |
| 2-of-3 multisig | Holds | Holds | Possible, with written instructions | More work, and one more thing to back up |
| Second key with a time lock | Doesn't help if the main key is stolen | Holds, after the wait | The best fit | You have to move the coins before the lock opens |
| Delay with a cancel | Holds, if something is watching | Doesn't help by itself | Doesn't help by itself | You wait for your own money |

A few things people often learn too late:

**Passphrase.** Some wallets call it the 25th word. There is no "wrong passphrase" message: every passphrase opens some wallet, even if it's an empty one. If you mistype it on day one, nothing will warn you. So wipe the device, restore it, check that you see the same first address, and only then send real money.

**2-of-3 multisig.** Two keys are enough to sign. But to rebuild the wallet you need the public part of all three. Your wallet can export this as a short text called a descriptor. Keep a copy of it with every key.

**Second key with a time lock.** Bitcoin can hold a rule like "this other key works only if the coins haven't moved for a year". Open-source wallets such as Liana are built around it. It's the closest thing to a will that the network itself enforces. A lock of this kind can last about fifteen months at most, so from time to time you have to send the coins to yourself. That's a useful habit anyway: it proves you still can.

**Delay with a cancel.** A withdrawal starts, then waits a few days, and during the wait you can call it off. This helps at the worst moment, when the thief already has the key that signs. The weak spot is just as clear: if nobody is watching during those days, the delay changes nothing. Bitcoin has no built-in instruction for this yet, so today it's done with transactions signed in advance. Those files need a backup too.

## So which one is right?

No setup passes all five tests for free. My advice is to start with the test that scares you most. If you rent a room and move often, it's probably loss. If people know you own bitcoin, it's theft. If you have children, it's heirs.

Fix that one first. Then run all five again, because the fix has moved something.

Small amounts don't need all of this at once. For many families, a 2-of-3 with clear notes is enough. The right setup is the one your family can still use without you.

## The ten-minute drill

Do it tonight, with one person you trust.

1. Ask the five questions out loud. Write down the one where you went quiet.
2. Write one page for the family: what exists, where the device is, who to call. Don't put a single word of the phrase on that page.
3. Add one rule to the page: nobody who calls, writes or offers help needs the phrase. Not support, not a bank, not a "recovery service".
4. Restore the wallet from its backup, on the device itself, never on a website. Try it with a small amount first. A backup you've never tested is only a hope.
5. Put today's date on the page and a reminder in your calendar for next year.

## Conclusion

Freeze, theft, loss, heirs, restore. If you can answer all five without a pause, you're ahead of most people who hold bitcoin.

I should say where I stand. The second question bothered me enough to build a vault around it: AnchorVaultCoin uses the delay and cancel from the table above. So weigh my words with that in mind. A vault like mine doesn't replace a backup, and it isn't a plan for heirs.

If you know a sixth test, tell me. I'll add it here with your name, as I did with Josh's.

