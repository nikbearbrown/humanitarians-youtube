# PEDAGOGY — How AI Agents Use Stablecoins for Payments (hai cli-explainer, STEM/AI concept video)

A concept video on why AI agents pay with stablecoins, built around one tension: the things that make stablecoins fit agents (software-controlled wallets, settlement in seconds, a public ledger) also remove the safety net people rely on with bank cards. Payment systems built around a person don't fit software that has no phone, no identity document and needs to pay fractions of a cent. Stablecoins do fit, and real protocols already use them (x402 with USDC; x402 on the XRP Ledger with XRP and RLUSD). The video ends on the open question: a final, auditable payment proves what the agent did, but not who is liable for it.

Sibling video: `how-ai-agents-are-changing-payments` (card-network agent payments, AP2). This video does not repeat its examples.

## Act structure

- B00A presenter intro (Humanitarians AI team) ✓
- B00 cold open — an agent hits a 402 Payment Required, pays in a stablecoin, gets the data, no person involved ✓
- B01 — why bank payments don't fit agents: two-proof authentication, settlement delay, card fees on tiny payments ✓
- B02 — what a stablecoin is: USDC, Circle's reserves and monthly checks, the GENIUS Act ✓
- B03 — why agents prefer them: programmable, fast, auditable; the catch: final, no chargeback ✓
- B04 — real examples: x402 (Coinbase, Circle among launch partners, mostly USDC); x402 on the XRP Ledger (XRP, RLUSD), t54 Labs' figures ✓
- B05 — the open question: liability; US unauthorized-transfer rules written for people; ledger proof isn't liability ✓
- B06 — HANDOFF: write three rules for an agent's wallet, then ask who you'd call if it broke one ✓
- B07 — OUTRO ✓

## Evidence discipline

| Claim | Source | Verdict |
|---|---|---|
| x402 reuses HTTP 402 "Payment Required": the server returns a price and wallet address, the client resends with a signed payment | Decrypt, "What Is x402? How AI Agents Pay With Crypto"; The Block, "What is Coinbase's x402 protocol?" | OK — consistent across two explainers. The cold open dramatizes this flow; it is not a specific logged transaction |
| In Europe, online card payments usually need strong customer authentication: two of knowledge, possession, inherence | EU PSD2 and its SCA technical standards (Commission Delegated Regulation 2018/389) | CHECK — standard regulatory fact, written from general knowledge; the regulation was not re-read for this video. "Usually" covers the exemptions (low-value, trusted merchants, etc.) |
| A US bank transfer can take a business day to settle | Nacha ACH rules (standard ACH settles in 1–2 business days; Same Day ACH exists) | CHECK — general knowledge, not re-read. "Can take" avoids claiming all transfers are slow |
| Card fees make fraction-of-a-cent payments impractical | Reasoning: typical card pricing includes a fixed per-transaction fee | OK — framed as reasoning, no fee figure stated on screen |
| USDC, issued by Circle, is one of the largest stablecoins | Widely reported market data | OK — "one of the largest", no rank or figure |
| Circle says USDC is backed by cash and cash equivalents, mostly short-term US Treasuries | Circle, "The Genius Act is now US law" (reserve fund "can contain short-dated US Treasuries, overnight US Treasury repurchase agreements, and cash"); Circle blog on GENIUS readiness ("cash and highly liquid cash equivalents, primarily short-duration US Treasury bills") | OK — attributed to Circle |
| A Big Four accounting firm checks those reserves every month | Circle GENIUS Act page: "Reserve assurances are issued monthly by a Big Four accounting firm" | OK — directly stated |
| Since July 2025, the GENIUS Act requires payment stablecoins to be fully backed by reserves like these | Gibson Dunn, "The GENIUS Act: A New Era of Stablecoin Regulation" (July 2025); EY GENIUS Act briefing (July 2025); Georgetown ILJ (1:1 reserves in cash, deposits, short-term Treasuries) | OK on reserves. Signing date (18 July 2025) is from memory and the July 2025 publication dates; Circle's page gives no date. Narration says only "July 2025" |
| An agent controls a wallet with a cryptographic key; code can set rules such as a spending limit | How blockchain wallets work; Ripple/Privy embedded agent wallets | OK — framed as mechanism |
| A payment settles in seconds; the network fee can be a fraction of a cent | XRPL ledgers close every few seconds; Base layer-2 fees | OK — "can be", no specific figure |
| Every payment is recorded on a public ledger anyone can check | How public blockchains work | OK |
| A confirmed payment is final; no chargeback | Covington/Venable commentary: stablecoin rails lack card-network chargeback infrastructure | OK |
| In May 2025, Coinbase launched x402 | Cointelegraph via TradingView (announced 6 May 2025); The Block | OK — secondary sources agree. Coinbase's own page returned 403 and was not read |
| Agents pay mostly in USDC | The Block; Decrypt | OK — secondary sources agree (Base no longer named, to save time) |
| Circle was among the launch partners | Cointelegraph via TradingView (partners: AWS, Circle, Anthropic, Near); PaymentExpert, 7 May 2025 (Circle's Gagan Mac quoted praising it) | OK — Circle's own executive is quoted at launch. AWS and Anthropic are not narrated: one secondary source only |
| The XRP Ledger supports x402 payments in XRP or RLUSD | xrpl.org, "Agentic Payments with X402 on the XRP Ledger": agents "can pay for X402-gated services using XRP or RLUSD on day one" | OK — directly stated |
| RLUSD is Ripple's dollar stablecoin | Ripple, XRPL AI Starter Kit | OK |
| t54 Labs processes x402 payments on the XRP Ledger (runs a facilitator) | xrpl.org: implementation "contributed by T54"; T54 "operates a hosted Mainnet facilitator" | OK — directly stated |
| Over 16 million agent payments, worth about $125K in total | Bitcoin.com, 30 Nov 2026, quoting t54 Labs' November recap: "more than 16.4 million payments worth over $125,000" | OK — company-reported; the narration says "the company's own numbers" |
| Under a cent each, on average | Arithmetic: $125,000 / 16.4M ≈ $0.008 | OK — derived |
| US rules on unauthorized transfers were written for people; unresolved whether giving an agent credentials counts as authorization | Venable, "When AI Made the Purchase, What Did the Consumer Authorize, and Who Bears the Risk?" (Dec 2026); Fenwick, "Is 2026 the Year of Agentic Payments?"; Payments Dive | OK — "lawyers still disagree" matches "unresolved" in the commentary |
| On a stablecoin there's often no chargeback | Same commentary: fewer recovery paths without card-network chargebacks | OK — "often", since some issuers can freeze tokens |
| The ledger proves what was paid, but not who should have stopped it | The video's framing | OK — framed as the open question, not a sourced finding |

## Friction protected

- Kept: the t54 figures are called "the company's own numbers". They come from t54 Labs' own recap, quoted by Bitcoin.com, and nobody has audited them.
- Kept: "over 16 million", not 16.4 million. The count keeps rising, and the exact figure would date the video.
- Kept: Circle's reserves described as "cash and cash equivalents, mostly short-term US Treasuries", not "cash and Treasury bills". Circle's page also lists overnight repurchase agreements.
- Dropped: the x402 Foundation at the Linux Foundation (2026). A single secondary source gave the date, and the merged beat needed the time.
- Dropped: "97% of onchain agent transactions use x402". It traces back to Coinbase and couldn't be checked.
- Dropped: Mastercard settling agent payments in RLUSD on the XRP Ledger. It's an announced direction with no evidence of live volume.
- Dropped: Anthropic and AWS as named x402 launch partners. Only one secondary source supports them; Circle is named because its own executive is quoted at launch.
- Dropped for length: KYC/account opening (B01), Base network (B04), "and to whom" (B05).
- Kept: the cold open describes how x402 works, not a specific transaction. B04 then says "That cold open is a real protocol", not "a real payment".
- Kept: "fast", not "instant". Settlement takes seconds.
- Kept: the liability question is left open. No source allocates liability, and the video doesn't guess who should pay.

## Open checks before audio

1. The GENIUS Act signing month (July 2025): confirm against congress.gov or the White House record.
2. B01 bank facts (SCA, ACH timing): standard facts, not re-read for this video.

VERDICT: PASS (signed by the human reviewer, 2026-12-10)
