# STEM Video: How AI Agents Use Stablecoins for Payments — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Humanitarians AI team.
This video is about how AI agents pay for things with stablecoins: why bank payments don't fit software that runs on its own, and what happens when an agent's payment goes wrong.

## B00 — Cold open
An AI agent asks a website for a piece of data. The server doesn't refuse. It answers with an old, almost unused web code, 402: Payment Required, along with a price and a wallet address. The agent signs a payment in a stablecoin, sends the request again, and gets the data. No card form, no login, and no person approving it.

## B01 — Why bank payments don't fit agents
Method: start with the payment systems we have. They were built around a person. In Europe, online card payments usually need two proofs, like a password and your phone. A US bank transfer can take a business day to settle. An agent has no phone and can't wait, and card fees make fraction-of-a-cent payments impractical.

## B02 — What a stablecoin is
A stablecoin is a digital token on a blockchain, designed to hold a steady value, usually one US dollar. USDC, issued by Circle, is one of the largest. Circle says USDC is backed by cash and cash equivalents, mostly short-term US Treasuries, and a Big Four accounting firm checks those reserves every month. Since July 2025, a US federal law, the GENIUS Act, requires payment stablecoins to be fully backed by reserves like these.

## B03 — Why agents prefer them
Stablecoins give agents three things bank payments don't. First, they're programmable: an agent controls a wallet with a cryptographic key, so software can pay, and code can set the rules, like a spending limit, without waiting for a person. Second, they're fast: a payment settles in seconds, any time of day, and the network fee can be a fraction of a cent. Third, they're auditable: every payment is recorded on a public ledger that anyone can check. There's a catch, though. A confirmed payment is final. There's no chargeback button.

## B04 — Real examples: x402 with USDC, and the XRP Ledger
That cold open is a real protocol. Coinbase launched x402 in May 2025, with Circle among the launch partners. Agents pay mostly in USDC. It also runs on the XRP Ledger, in XRP or RLUSD, Ripple's stablecoin. t54 Labs, which processes those payments, reports over 16 million of them, worth about 125 thousand dollars: under a cent each, by its own numbers.

## B05 — The open question: liability
So who's responsible when an agent pays the wrong party? US rules on unauthorized transfers were written for people, and it's unresolved whether giving an agent your credentials counts as authorization. On a stablecoin, there's often no chargeback. The ledger proves what was paid. It doesn't say who should have stopped it. That's still open.

## B06 — Handoff
Your turn. Pick one task you'd let an agent pay for, like buying data or calling an API. Write down three rules for its wallet: the most it can spend per payment, the most per day, and who it's allowed to pay. Then ask yourself: if it breaks one of those rules, who do you call?

## B07 — Outro
How AI Agents Use Stablecoins for Payments. Built with Claude, for Humanitarians AI.
