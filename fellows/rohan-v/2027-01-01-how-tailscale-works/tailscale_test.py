"""Evidence for "How Tailscale Works": the steps Tailscale describes, rebuilt small enough to check.

  python tailscale_test.py      # about half a minute, standard library + numpy, no network

1. keys    X25519 and ChaCha20-Poly1305 written out from RFC 7748 and RFC 8439 and checked against the RFCs' own test values:
           two devices swap public keys and reach the same secret; a relay in the middle only sees scrambled bytes.
2. routers a packet-by-packet model of two home routers (address translation + "only let in replies"): one side calling, both
           sides calling, and how long the opening lasts.
3. hard    a router that uses a new outside port for every destination: how many random knocks it takes to hit one of 256
           open ports, by simulation and by formula, next to the figures Tailscale publishes.
4. mesh    how many key entries a network of N devices needs by hand.
This is a model of the method, not Tailscale's code. evidence/live.json holds the delays measured on my own network.
"""
import hashlib
import json
import statistics
import struct
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "evidence"
log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    log.append(s)
    print(s)


# ---------- 1. keys ----------
P = 2**255 - 19


def x25519(k, u):
    k = bytearray(k)
    k[0] &= 248
    k[31] = (k[31] & 127) | 64
    k = int.from_bytes(k, "little")
    x1 = int.from_bytes(u, "little") & (2**255 - 1)
    x2, z2, x3, z3, swap = 1, 0, x1, 1, 0
    for t in reversed(range(255)):
        b = k >> t & 1
        if swap ^ b:
            x2, x3, z2, z3 = x3, x2, z3, z2
        swap = b
        A, B, C, D = (x2 + z2) % P, (x2 - z2) % P, (x3 + z3) % P, (x3 - z3) % P
        AA, BB, DA, CB = A * A % P, B * B % P, D * A % P, C * B % P
        E = (AA - BB) % P
        x3, z3 = (DA + CB) ** 2 % P, x1 * (DA - CB) ** 2 % P
        x2, z2 = AA * BB % P, E * (AA + 121665 * E) % P
    if swap:
        x2, x3, z2, z3 = x3, x2, z3, z2
    return (x2 * pow(z2, P - 2, P) % P).to_bytes(32, "little")


BASE = (9).to_bytes(32, "little")


def chacha_block(key, counter, nonce):
    s = list(struct.unpack("<16I", b"expand 32-byte k" + key + struct.pack("<I", counter) + nonce))
    w = s[:]
    rot = lambda v, c: (v << c | v >> 32 - c) & 0xFFFFFFFF

    def q(a, b, c, d):
        for x, y, z, r in ((a, b, d, 16), (c, d, b, 12), (a, b, d, 8), (c, d, b, 7)):
            w[x] = (w[x] + w[y]) & 0xFFFFFFFF
            w[z] = rot(w[z] ^ w[x], r)
    for _ in range(10):
        for c in ((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15), (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14)):
            q(*c)
    return struct.pack("<16I", *((a + b) & 0xFFFFFFFF for a, b in zip(w, s)))


def chacha(key, counter, nonce, data):
    out = b""
    for i in range(0, len(data), 64):
        out += bytes(a ^ b for a, b in zip(data[i:i + 64], chacha_block(key, counter + i // 64, nonce)))
    return out


def poly1305(key, msg):
    r = int.from_bytes(key[:16], "little") & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF
    a = 0
    for i in range(0, len(msg), 16):
        a = (a + int.from_bytes(msg[i:i + 16] + b"\x01", "little")) * r % (2**130 - 5)
    return ((a + int.from_bytes(key[16:], "little")) % 2**128).to_bytes(16, "little")


def seal(key, nonce, text, aad=b""):
    c = chacha(key, 1, nonce, text)
    pad = lambda b: b + b"\0" * (-len(b) % 16)
    return c + poly1305(chacha_block(key, 0, nonce)[:32], pad(aad) + pad(c) + struct.pack("<QQ", len(aad), len(c)))


def unseal(key, nonce, box, aad=b""):
    """The text, or None when the key is wrong or a byte was changed."""
    text = chacha(key, 1, nonce, box[:-16])
    return text if seal(key, nonce, text, aad) == box else None


h = bytes.fromhex
# RFC 7748 section 6.1
a_priv, b_priv = h("77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a"), h("5dab087e624a8a4b79e17f8b83800ee66f3bb1292618b6fd1c2f8b27ff88e0eb")
assert x25519(a_priv, BASE) == h("8520f0098930a754748b7ddcb43ef75a0dbf3a0d26381af4eba4a98eaa9b4e6a")
assert x25519(a_priv, x25519(b_priv, BASE)) == h("4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742")
# RFC 8439 section 2.8.2
k, n = bytes(range(0x80, 0xA0)), h("070000004041424344454647")
sun = (b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it.")
assert seal(k, n, sun, h("50515253c0c1c2c3c4c5c6c7"))[-16:] == h("1ae10b594f09e26a7e902ecbd0600691")
say("keys: X25519 and ChaCha20-Poly1305 match the RFC 7748 and RFC 8439 test values")

priv = {d: hashlib.sha256(f"demo {d}".encode()).digest() for d in ("phone", "computer", "relay")}     # demo keys, made from fixed words
pub = {d: x25519(v, BASE) for d, v in priv.items()}
s1, s2 = x25519(priv["phone"], pub["computer"]), x25519(priv["computer"], pub["phone"])
text = b"holiday-photo.jpg"
box = seal(s1, bytes(12), text)
relay_tries = [x25519(priv["relay"], pub["phone"]), x25519(priv["relay"], pub["computer"]), pub["phone"], pub["computer"]]
tampered = bytes([box[0] ^ 1]) + box[1:]
keys = {"same_secret": s1 == s2, "text": text.decode(), "relay_sees": box.hex(), "computer_reads": unseal(s2, bytes(12), box).decode(),
        "relay_opens": sum(unseal(t, bytes(12), box) is not None for t in relay_tries), "relay_keys_tried": len(relay_tries),
        "changed_byte_accepted": unseal(s2, bytes(12), tampered) is not None,
        "phone_public": pub["phone"].hex(), "computer_public": pub["computer"].hex()}
assert keys["same_secret"] and keys["relay_opens"] == 0 and not keys["changed_byte_accepted"]
say("keys: both devices get the same secret:", keys["same_secret"], "| computer reads:", keys["computer_reads"],
    "| relay opens it with the", len(relay_tries), "keys it has:", keys["relay_opens"], "| a changed byte is accepted:", keys["changed_byte_accepted"])
say("keys: the relay sees", box.hex())

# ---------- 2. two routers ----------
TIMEOUT = 30.0          # seconds a router remembers an outgoing packet (Tailscale: "a common value for UDP is 30 seconds")


class Router:
    """A home router: rewrites the source port, and lets a packet in only if something inside wrote to that sender lately."""

    def __init__(self, ip, hard, rng):
        self.ip, self.hard, self.rng = ip, hard, rng
        self.port, self.sent = {}, {}

    def outside(self, sock, dest):
        key = (sock, dest) if self.hard else sock
        if key not in self.port:
            self.port[key] = int(self.rng.integers(1024, 65536))
        return self.ip, self.port[key]

    def out(self, sock, dest, now):
        src = self.outside(sock, dest)
        self.sent[(src[1], dest)] = now
        return src

    def allows(self, port, src, now):
        t = self.sent.get((port, src))
        return t is not None and now - t <= TIMEOUT


def dial(hard_a, hard_b, b_calls, seed, rounds=10):
    """A calls B's outside address once a second; B calls back if b_calls. Packets let in, per side."""
    rng = np.random.default_rng(seed)
    A, B, helper = Router("A", hard_a, rng), Router("B", hard_b, rng), ("helper", 3478)
    seen_a, seen_b = A.out("pc", helper, 0), B.out("phone", helper, 0)       # the helper tells each side its outside address
    got = {"at_b": 0, "at_a": 0}
    for i in range(rounds):
        now = i + 1.0
        if b_calls:
            src = B.out("phone", seen_a, now)
            got["at_a"] += A.allows(seen_a[1], src, now)
        src = A.out("pc", seen_b, now + .5)
        got["at_b"] += B.allows(seen_b[1], src, now + .5)
    return got


N = 2000
R = {"one_side_calls": [dial(False, False, False, s) for s in range(N)], "both_call": [dial(False, False, True, s) for s in range(N)],
     "one_hard_router": [dial(True, False, True, s) for s in range(N)]}
routers = {k: {"runs": N, "runs_connected": sum(g["at_a"] > 0 and g["at_b"] > 0 for g in v), "first_packet_blocked": None,
               "packets_sent_to_b": N * 10, "packets_let_in_at_b": sum(g["at_b"] for g in v)} for k, v in R.items()}
for k, v in routers.items():
    v.pop("first_packet_blocked")
    say(f"routers: {k}: connected in {v['runs_connected']} of {v['runs']} runs; {v['packets_let_in_at_b']} of {v['packets_sent_to_b']} packets let in")
both = R["both_call"][0]
routers["both_call"]["packets_let_in_at_a_of_10"] = both["at_a"]
say("routers: both call: the first packet is blocked, the other", both["at_a"], "of 10 get in")
rng = np.random.default_rng(0)
B = Router("B", False, rng)
B.out("phone", ("A", 5), 0)
p = B.port["phone"]
routers["opening_seconds"] = {s: B.allows(p, ("A", 5), s) for s in (10, 29, 31, 60)}
say("routers: after one outgoing packet, is a reply let in N seconds later?", routers["opening_seconds"])

# ---------- 3. a hard router ----------
PORTS, OPEN, TRIALS = 65535, 256, 40000
rng = np.random.default_rng(7)
# each knock goes to a random port; the 256 open ones sit anywhere. First hit = a geometric wait, simulated knock by knock.
first = np.full(TRIALS, 10**9)
for t in range(0, 4096, 256):
    live = np.flatnonzero(first == 10**9)
    hit = rng.integers(0, PORTS, (len(live), 256)) < OPEN           # which ports are open doesn't matter: the knocks are random
    any_ = hit.any(1)
    first[live[any_]] = t + hit[any_].argmax(1) + 1
formula = lambda n: 1 - (1 - OPEN / PORTS) ** n
TS = {174: 50, 256: 64, 1024: 98, 2048: 99.9}
hard = {"open_ports": OPEN, "ports": PORTS, "trials": TRIALS, "median_knocks": int(np.median(first)), "table": {}}
for n, theirs in TS.items():
    hard["table"][n] = {"simulated_pct": round(float((first <= n).mean() * 100), 2), "formula_pct": round(formula(n) * 100, 2), "tailscale_pct": theirs}
    say(f"hard: {n} knocks: simulated {hard['table'][n]['simulated_pct']}%, formula {hard['table'][n]['formula_pct']}%, Tailscale's table {theirs}%")
hard["one_open_port_1024_knocks_pct"] = round((1 - (1 - 1 / PORTS) ** 1024) * 100, 2)
hard["first_hit_deciles"] = [int(x) for x in np.percentile(first, range(10, 100, 10))]
hard["sample_first_hits"] = [int(x) for x in first[:400]]
say("hard: median knocks to get in:", hard["median_knocks"], "| with one open port, 1024 knocks:", hard["one_open_port_1024_knocks_pct"], "%")

# ---------- 4. mesh ----------
mesh = {n: n * (n - 1) for n in (3, 5, 10, 50)}
say("mesh: key entries to fill in by hand for N devices:", mesh)

# ---------- live delays (measured separately with `tailscale ping`, addresses and names never saved) ----------
live = json.loads((OUT / "live.json").read_text(encoding="utf-8"))
for d in live["devices"]:
    say(f"live: {d['device']}: {d['path']}, {len(d['ms'])} replies of {d['sent']}" + (f", median {statistics.median(d['ms'])} ms" if d["ms"] else ""))

(OUT / "measurements.json").write_text(json.dumps({"keys": keys, "routers": routers, "hard": hard, "mesh": mesh,
    "live": [{**d, "median_ms": statistics.median(d["ms"]) if d["ms"] else None} for d in live["devices"]]}, indent=1), encoding="utf-8")
(OUT / "run.log").write_text("\n".join(log) + "\n", encoding="utf-8")
