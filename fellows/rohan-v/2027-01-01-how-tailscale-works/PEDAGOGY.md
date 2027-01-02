# PEDAGOGY — "How Tailscale Works"

How the reel teaches someone who has a phone, a computer and a router, and has never thought about how they find each other.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one phone calling one computer, carried through the film. "NAT",
"port", "UDP", "WireGuard" and "VPN" are never said; a port is a door, a packet is a message.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | how can my phone reach my PC? | expect an answer with three parts |
| B01 THE ROUTER | 20,000 messages, none in | say why you can't just call home |
| B02 THE KEYS | two keys make one secret | say what the server knows and doesn't |
| B03 BOTH CALL | 0 of 2,000 becomes 2,000 of 2,000 | explain the trick in one sentence |
| B04 RANDOM DOORS | 174 knocks for an even chance | say why opening more doors helps |
| B05 THE RELAY | scrambled in the middle, readable at the end | say why a relay is safe to use |
| B06 NO MIDDLE | 90 keys, two machines at about 27 ms | say what Tailscale saves you from doing |
| B07 WHAT TO DO | install, sign in, two-step login | set it up with the one risk covered |
| B08 OUTRO | two calls meet in the middle | — |

## Choices worth defending

- **The failure comes first.** One side calling fails every time, so both sides calling has something to fix.
- **The door wall is drawn to count.** One dot for each of the 65,535 doors, 256 of them open.
- **The locked message is a real one.** The characters on screen are what the encryption gives for "holiday-photo.jpg".
- **The advice names the risk.** One account opens every device, so that account gets the two-step login.
