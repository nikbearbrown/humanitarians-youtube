# SOURCES — How Tailscale Works

Pages fetched and read 2026-12-31 and 2027-01-01. No person is named here, in the narration or on screen (fellows-repo rule).

## How it works

- Tailscale, "How Tailscale works". Key pairs, the coordination server as a "shared drop box for public keys", the mesh, and the
  encrypted relays. <https://tailscale.com/blog/how-tailscale-works>
- Tailscale, "How NAT traversal works". Firewalls that only let replies in, both sides sending at once, hard routers, the
  256-port trick and its table, and relays. <https://tailscale.com/blog/how-nat-traversal-works>

## Documentation

- "DERP servers": what the relays do and don't see. <https://tailscale.com/kb/1232/derp-servers>
- "Tailscale encryption": private keys stay on the device. <https://tailscale.com/kb/1504/encryption>
- "Connection types": direct, peer relay and DERP. <https://tailscale.com/kb/1257/connection-types>

## The standards used in the test

- RFC 7748, "Elliptic Curves for Security" (X25519 and its test values). <https://www.rfc-editor.org/rfc/rfc7748>
- RFC 8439, "ChaCha20 and Poly1305 for IETF Protocols" (test values). <https://www.rfc-editor.org/rfc/rfc8439>

## The test material

`tailscale_test.py` and its outputs, written here. The delays in `evidence/live.json` were measured on Rohan's own devices with
Tailscale's own ping; device names, addresses and relay locations were not saved.
