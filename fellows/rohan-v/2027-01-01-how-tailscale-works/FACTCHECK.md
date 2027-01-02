# FACTCHECK — How Tailscale Works

Status: checked claim by claim by Claude, 2027-01-01, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Three kinds of source:

- **MODEL**: `tailscale_test.py` → `evidence/run.log`, `evidence/measurements.json`. The key exchange and the encryption are the
  real algorithms, checked against the test values in RFC 7748 and RFC 8439. The two routers are a small model written here, not
  Tailscale's code.
- **LIVE**: Tailscale's own ping from Rohan's computer to his own devices, 1 Jan 2027 (`evidence/live.json`). Only the delays were
  kept: no device names, addresses or relay locations.
- **SOURCED**: Tailscale's engineering posts and documentation, listed in [SOURCES.md](./SOURCES.md).

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B00 | Tailscale lets my phone reach my computer without opening my network to everyone | no public open ports | SOURCED: how it works: "avoids the need for firewall configurations or any public-facing open ports" | PASS |
| B01 | Your router lets replies in and blocks everything else | the usual setting | SOURCED: NAT post: the most common configuration "allows all outbound connections and blocks all inbound connections"; an inbound packet is allowed if a matching outbound one was seen | PASS (simplified: owners can add exceptions) |
| B01 | I modelled two home routers and sent 20,000 messages from one side; none got in | 0 of 20,000 | MODEL (2,000 runs of 10 packets) | PASS |
| B02 | Each device makes a pair of keys; the private key never leaves it | mechanism | SOURCED: how it works: each node makes a random key pair; "the private key never, ever leaves its node" | PASS |
| B02 | The public key goes to Tailscale's server, like a shared drop box | mechanism | SOURCED: "essentially, a shared drop box for public keys" | PASS |
| B02 | Own private key + the other's public key give both the same secret | same secret: yes | MODEL (X25519, RFC 7748) | PASS (simplified: WireGuard mixes in short-lived keys as well, and renews them) |
| B02 | That locks everything they send | encryption end to end | SOURCED: only the two nodes talking "are able to encrypt or decrypt packets" | PASS |
| B03 | The devices learn each other's address, and both call at the same time | mechanism | SOURCED: NAT post: "simultaneous transmission" lets both sides through; addresses come through the coordination server | PASS |
| B03 | The router treats the other call as the reply, and lets it in | mechanism | SOURCED: NAT post, two-firewall example | PASS |
| B03 | Connected 2,000 times out of 2,000; one side only: 0 | 2,000 of 2,000; 0 of 2,000 | MODEL (two ordinary routers) | PASS (the first message on one side is blocked; the next ones get in) |
| B04 | Some routers pick a random door for every call, out of sixty-five thousand | 65,535 ports | SOURCED: NAT post on "hard" NATs: "65,535 possibilities" | PASS |
| B04 | That side opens 256 doors; the other knocks at random | 256 | SOURCED: NAT post, "The benefits of birthdays" | PASS |
| B04 | 174 knocks: about half; 1,024: 98% | 49.3%; 98.2% (and 256: 63.2%) | MODEL, 40,000 trials; Tailscale's table says 50%, 98%, 64% | PASS |
| B04 | The wall: one dot per door, one run of the search | first hit on knock 178, the median | MODEL | PASS (one typical run, chosen because it is the median) |
| B05 | If nothing works, a relay passes the messages along, and can't read them | DERP relay | SOURCED: how it works: "there is never a way for a DERP server to decrypt your traffic" | PASS (every connection also starts through a relay; the film leaves that out) |
| B05 | This is all the relay would see; none of its keys open it; the computer opens it | 33 scrambled bytes; 0 of 4 keys; "holiday-photo.jpg" | MODEL (ChaCha20-Poly1305, RFC 8439) | PASS |
| B06 | No central computer that everything has to go through | mesh | SOURCED: how it works, mesh section | PASS (except when the relay is used) |
| B06 | Ten devices would need ninety keys copied by hand | 10 × 9 = 90 | MODEL (each device needs the public key of the other nine) | PASS |
| B06 | Two machines on my own network connected directly, in about 27 milliseconds | medians 26.5 and 28.0 ms, 20 of 20 replies each | LIVE | PASS |
| B07 | Install it on each device, sign in with the same account; two-step login | advice | SOURCED: how it works: login uses an identity provider and its two-factor settings; devices in one account exchange keys | PASS |

## Honest limits (said or shown where they matter)

- **The routers are my own model**, and the narration says so. Real routers differ; Tailscale's post describes many kinds.
- **The live test is two machines from one place**, on one day. They were close enough to answer in under 40 ms. The phone was
  asleep and didn't answer, so the film's phone-to-computer link is an illustration, not a measurement.
- **The 256-door trick needs one ordinary router.** With a hard router on both sides, Tailscale gives the chance as 0.01%, and the relay is
  used instead.
- **Two things left out to keep it short:** every connection starts through a relay and then moves to the direct path, and another
  of your own devices can act as a relay.
- This film is not sponsored. Rohan uses Tailscale for his own devices.
