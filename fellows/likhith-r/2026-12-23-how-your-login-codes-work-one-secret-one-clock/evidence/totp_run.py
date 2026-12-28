#!/usr/bin/env python3
"""Evidence for the TOTP explainer (claude-hai-totp).

Standard library only (hmac, hashlib, struct, base64, fractions, json, re).
No network, no real accounts. The RFC texts were saved earlier into
evidence/sources/ (fetched live from rfc-editor.org); this script only READS
those local files to pull out the official test tables.

  (a) A from-scratch TOTP (RFC 6238) on top of HOTP (RFC 4226), checked
      against every row of RFC 6238 Appendix B, RFC 4226 Appendix D and the
      RFC 4226 section 5.4 truncation example.
  (b) One worked example, step by step, with an obviously FAKE demo secret.
      These are the numbers the on-screen walkthrough uses.
  (c) Guessing arithmetic: one guess, one 30-second window, one day, with and
      without a limit on tries.

Writes evidence/run.log (human-readable) and evidence/totp.json (the only
source of numbers for the Remotion scenes).

Run:  python3 evidence/totp_run.py
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import re
import struct
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
LOG_LINES: list[str] = []


def log(s: str = "") -> None:
    LOG_LINES.append(s)
    print(s)


# ---------------------------------------------------------------- the algorithm
def hotp_steps(key: bytes, counter: int, digits: int = 6, algo=hashlib.sha1) -> dict:
    """RFC 4226 HOTP, every intermediate value kept."""
    msg = struct.pack(">Q", counter)                  # 8-byte big-endian counter
    mac = hmac.new(key, msg, algo).digest()           # HS = HMAC(K, C)
    offset = mac[-1] & 0x0F                            # low 4 bits of the LAST byte
    four = mac[offset:offset + 4]                      # P = String[offset..offset+3]
    p = struct.unpack(">I", four)[0]
    snum = p & 0x7FFFFFFF                              # last 31 bits (drop the sign bit)
    code = snum % (10 ** digits)
    return {
        "counter": counter,
        "msg_hex": msg.hex(),
        "mac": mac,
        "offset": offset,
        "four": four,
        "p": p,
        "snum": snum,
        "code": code,
        "code_str": str(code).zfill(digits),
    }


def hotp(key: bytes, counter: int, digits: int = 6, algo=hashlib.sha1) -> str:
    return hotp_steps(key, counter, digits, algo)["code_str"]


def window(unix_time: int, step: int = 30, t0: int = 0) -> int:
    """RFC 6238: T = floor((Current Unix time - T0) / X)."""
    return (unix_time - t0) // step


def totp(key: bytes, unix_time: int, digits: int = 6, algo=hashlib.sha1) -> str:
    return hotp(key, window(unix_time), digits, algo)


# ------------------------------------------------- (a) official test vectors
def parse_rfc6238_table(text: str) -> list[tuple[int, str, str, str]]:
    rows = []
    for m in re.finditer(
        r"\|\s*(\d+)\s*\|\s*\d{4}-\d\d-\d\d\s*\|\s*([0-9A-F]{16})\s*\|\s*(\d{8})\s*\|\s*(SHA\d+)\s*\|",
        text,
    ):
        rows.append((int(m.group(1)), m.group(2), m.group(3), m.group(4)))
    return rows


def parse_rfc4226_appendix_d(text: str) -> tuple[dict, dict]:
    part = text[text.index("Appendix D - HOTP Algorithm: Test Values\n"):]
    part = part[:part.index("Appendix E")]
    macs = {int(c): h for c, h in re.findall(r"^\s{3}(\d)\s{8}([0-9a-f]{40})\s*$", part, re.M)}
    trunc = {
        int(c): (hx, int(dec), code)
        for c, hx, dec, code in re.findall(r"^\s{3}(\d)\s+([0-9a-f]{7,8})\s+(\d+)\s+(\d{6})\s*$", part, re.M)
    }
    return macs, trunc


def section_a() -> dict:
    log("=" * 78)
    log("(a) From-scratch TOTP vs the official RFC test tables")
    log("=" * 78)
    t6238 = (SRC / "rfc6238" / "rfc6238.txt").read_text()
    t4226 = (SRC / "rfc4226" / "rfc4226.txt").read_text()

    # Seeds exactly as RFC 6238 Appendix A's reference code gives them
    # (seed / seed32 / seed64): the ASCII digits "1234567890" repeated.
    seeds = {
        "SHA1": (b"12345678901234567890", hashlib.sha1),
        "SHA256": (b"12345678901234567890123456789012", hashlib.sha256),
        "SHA512": (b"1234567890" * 6 + b"1234", hashlib.sha512),
    }
    rows = parse_rfc6238_table(t6238)
    assert len(rows) == 18, f"expected 18 rows in RFC 6238 Table 1, parsed {len(rows)}"
    log(f"RFC 6238 Appendix B, Table 1: {len(rows)} rows parsed from evidence/sources/rfc6238/rfc6238.txt")
    log("Time step X = 30, T0 = 0, 8 digits.")
    log(f"{'time (s)':>12}  {'T (hex)':>16}  {'mode':>6}  {'expected':>8}  {'ours':>8}  result")
    passed = 0
    results = []
    for t, t_hex, expected, mode in rows:
        key, algo = seeds[mode]
        T = window(t)
        ours_hex = f"{T:016X}"
        ours = totp(key, t, digits=8, algo=algo)
        ok = ours == expected and ours_hex == t_hex
        passed += ok
        results.append({"time": t, "T_hex": t_hex, "mode": mode, "expected": expected, "ours": ours, "pass": ok})
        log(f"{t:>12}  {ours_hex:>16}  {mode:>6}  {expected:>8}  {ours:>8}  {'PASS' if ok else 'FAIL'}")
    log(f"RFC 6238 vectors: {passed}/{len(rows)} PASS")

    # RFC 4226 Appendix D: HOTP, secret "12345678901234567890", counts 0..9
    macs, trunc = parse_rfc4226_appendix_d(t4226)
    assert len(macs) == 10 and len(trunc) == 10, (len(macs), len(trunc))
    log("")
    log("RFC 4226 Appendix D (HOTP, 6 digits): HMAC, truncated value and code for counts 0-9")
    key = b"12345678901234567890"
    p2 = 0
    for c in range(10):
        s = hotp_steps(key, c)
        hx, dec, code = trunc[c]
        ok = s["mac"].hex() == macs[c] and s["snum"] == dec and int(hx, 16) == dec and s["code_str"] == code
        p2 += ok
        log(f"  count {c}: HMAC {s['mac'].hex()}  trunc {s['snum']:>10}  code {s['code_str']}  {'PASS' if ok else 'FAIL'}")
    log(f"RFC 4226 Appendix D: {p2}/10 PASS")

    # RFC 4226 section 5.4: the truncation worked example on given HMAC bytes
    ex = bytes.fromhex("1f8698690e02ca16618550ef7f19da8e945b555a")
    off = ex[-1] & 0x0F
    dbc = struct.unpack(">I", ex[off:off + 4])[0] & 0x7FFFFFFF
    ok54 = off == 0xA and ex[off:off + 4].hex() == "50ef7f19" and dbc % 10**6 == 872921
    log("")
    log(f"RFC 4226 section 5.4 example: offset {off} (0x{off:x}), 4 bytes {ex[off:off+4].hex()}, "
        f"code {dbc % 10**6}  {'PASS' if ok54 else 'FAIL'}")

    all_ok = passed == len(rows) and p2 == 10 and ok54
    log("")
    log(f"ALL OFFICIAL VECTORS: {'PASS' if all_ok else 'FAIL'}")
    if not all_ok:
        sys.exit(1)
    return {"rfc6238": results, "rfc6238_pass": passed, "rfc6238_total": len(rows),
            "rfc4226_appendix_d_pass": p2, "rfc4226_5_4_pass": ok54}


# ------------------------------------------------------ (b) the worked example
DEMO_SECRET = b"DEMO-SECRET-NOT-REAL"          # 20 bytes, FAKE, for the video only
DEMO_TIME = datetime(2026, 1, 1, 9, 0, 12, tzinfo=timezone.utc)


def bits_differ(a: bytes, b: bytes) -> int:
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))


def section_b() -> dict:
    log("")
    log("=" * 78)
    log("(b) Worked example (FAKE DEMO SECRET, never used anywhere real)")
    log("=" * 78)
    assert len(DEMO_SECRET) == 20
    b32 = base64.b32encode(DEMO_SECRET).decode()
    uri = f"otpauth://totp/Demo:demo@example.com?secret={b32}&issuer=Demo"
    log(f"Demo secret (ASCII): {DEMO_SECRET.decode()}   <- FAKE, labelled as such on screen")
    log(f"Demo secret (hex):   {DEMO_SECRET.hex()}")
    log(f"Demo secret (Base32, as a QR code carries it): {b32}")
    log(f"QR payload: {uri}")

    t = int(DEMO_TIME.timestamp())
    T = window(t)
    log("")
    log(f"Step 1  Clock: {DEMO_TIME.isoformat()} = Unix time {t:,} s")
    log(f"        {t:,} / 30 = {t/30:,.1f} -> window number T = {T:,} (seconds into window: {t % 30})")
    s = hotp_steps(DEMO_SECRET, T)
    log(f"        T as 8 bytes (big-endian): {s['msg_hex']}")
    log(f"Step 2  HMAC-SHA1(secret, T) = {s['mac'].hex()}  ({len(s['mac'])} bytes)")
    log("        bytes: " + " ".join(f"{i:02d}:{b:02x}" for i, b in enumerate(s["mac"])))
    log(f"Step 3  Last byte = 0x{s['mac'][-1]:02x}; its low 4 bits = 0x{s['offset']:x} -> offset = {s['offset']}")
    log(f"Step 4  Bytes {s['offset']}-{s['offset']+3}: {s['four'].hex()} = {s['p']:,}")
    log(f"        Drop the top bit (& 0x7fffffff): {s['snum']:,}"
        + ("  (top bit was 0, so unchanged)" if s["p"] == s["snum"] else "  (top bit was 1, removed)"))
    log(f"Step 5  {s['snum']:,} mod 1,000,000 = {s['code']}  -> code {s['code_str']}")

    # The server does the same, independently
    server_code = totp(bytes(DEMO_SECRET), t)
    phone_code = totp(DEMO_SECRET, t)
    log("")
    log(f"Phone computes {phone_code}; server, with its own copy of the secret and its own clock, computes {server_code}: "
        f"{'MATCH' if phone_code == server_code else 'MISMATCH'}")

    # Same inputs -> same output (determinism), many times
    repeats = {hmac.new(DEMO_SECRET, struct.pack('>Q', T), hashlib.sha1).hexdigest() for _ in range(1000)}
    log(f"Same secret + same window, 1,000 runs: {len(repeats)} distinct HMAC result(s)")

    # Without the secret: one changed bit in the key scrambles the result
    flipped = bytearray(DEMO_SECRET)
    flipped[-1] ^= 0x01
    s_wrong = hotp_steps(bytes(flipped), T)
    nbits = bits_differ(s["mac"], s_wrong["mac"])
    log(f"Secret with ONE bit flipped ('{bytes(flipped).decode()}'): HMAC {s_wrong['mac'].hex()}")
    log(f"        {nbits} of 160 HMAC bits differ; code {s_wrong['code_str']} instead of {s['code_str']}")

    # Neighbouring windows (clock drift tolerance)
    neigh = {d: hotp(DEMO_SECRET, T + d) for d in (-1, 0, 1)}
    log("")
    log("Neighbouring windows (what a server that allows +/-1 step would also accept):")
    for d, c in neigh.items():
        start = (T + d) * 30
        log(f"  T{d:+d} = {T+d:,}  {datetime.fromtimestamp(start, timezone.utc).strftime('%H:%M:%S')}"
            f"-{datetime.fromtimestamp(start + 29, timezone.utc).strftime('%H:%M:%S')} UTC  code {c}")

    # A short run of consecutive codes, for the hook's ticking phone
    seq = []
    for k in range(6):
        seq.append({"T": T + k, "start_utc": datetime.fromtimestamp((T + k) * 30, timezone.utc).strftime("%H:%M:%S"),
                    "code": hotp(DEMO_SECRET, T + k)})
    log("")
    log("Six consecutive windows (the phone's display, one per 30 s): "
        + ", ".join(f"{x['start_utc']} {x['code']}" for x in seq))

    return {
        "secret_ascii": DEMO_SECRET.decode(),
        "secret_hex": DEMO_SECRET.hex(),
        "secret_b32": b32,
        "qr_uri": uri,
        "time_iso": DEMO_TIME.isoformat(),
        "unix_time": t,
        "seconds_into_window": t % 30,
        "window": T,
        "window_div": f"{t/30:.1f}",
        "counter_hex": s["msg_hex"],
        "hmac_hex": s["mac"].hex(),
        "hmac_bytes": [f"{b:02x}" for b in s["mac"]],
        "last_byte": f"{s['mac'][-1]:02x}",
        "offset": s["offset"],
        "four_hex": s["four"].hex(),
        "four_bytes": [f"{b:02x}" for b in s["four"]],
        "p": s["p"],
        "snum": s["snum"],
        "top_bit_set": s["p"] != s["snum"],
        "code": s["code_str"],
        "phone_code": phone_code,
        "server_code": server_code,
        "determinism_distinct": len(repeats),
        "flipped_secret": bytes(flipped).decode(),
        "flipped_hmac_hex": s_wrong["mac"].hex(),
        "flipped_bits_differ": nbits,
        "flipped_code": s_wrong["code_str"],
        "neighbours": {str(d): c for d, c in neigh.items()},
        "sequence": seq,
    }


# ---------------------------------------------------- (c) guessing arithmetic
def pct(fr: Fraction) -> str:
    return f"{float(fr) * 100:.4g} %"


def one_in(fr: Fraction) -> str:
    return f"1 in {round(1 / float(fr)):,}"


def at_least_one(p: Fraction, n: int) -> float:
    """P(at least one success in n independent tries, each with chance p)."""
    return 1.0 - (1.0 - float(p)) ** n


def section_c() -> dict:
    log("")
    log("=" * 78)
    log("(c) Guessing arithmetic")
    log("=" * 78)
    codes = 10 ** 6
    windows_per_day = 24 * 60 * 60 // 30
    p1 = Fraction(1, codes)
    log(f"6 digits -> {codes:,} possible codes. One random guess: {one_in(p1)} ({pct(p1)}).")
    # RFC 4226 A.4.2: the modulo bias makes the best guesses very slightly better
    q, r = divmod(2 ** 31, codes)
    pb = Fraction(q + 1, 2 ** 31)
    log(f"RFC 4226 A.4.2 bias check: (q, r) = divmod(2^31, 10^6) = ({q:,}, {r:,}); best single guess = (q+1)/2^31 = "
        f"{float(pb):.9f} = {float(pb) * codes:.8f} / 10^6 (still {one_in(pb)})")
    log(f"Windows per day: 86,400 / 30 = {windows_per_day:,}")

    out = {"codes": codes, "windows_per_day": windows_per_day, "p_one_guess": float(p1),
           "rfc4226_bias_factor": float(pb) * codes, "scenarios": []}

    def scen(name: str, tries_per_window: int | None, accepted: int, note: str, total_cap: int | None = None):
        # accepted = how many windows' codes the server accepts (1 = exact, 3 = +/-1 step)
        p_try = Fraction(accepted, codes)
        if total_cap is not None:
            tries_day = total_cap
            p_window = None
            p_day = min(1.0, float(p_try) * total_cap)  # distinct guesses: exactly s*v/10^6 (RFC 4226 Sec formula)
        else:
            tries_day = tries_per_window * windows_per_day
            # within one window the attacker can use distinct guesses: exact = min(1, v*s/10^6)
            p_window = min(1.0, tries_per_window * accepted / codes)
            p_day = 1.0 - (1.0 - p_window) ** windows_per_day
        row = {"name": name, "tries_per_window": tries_per_window, "accepted_codes": accepted,
               "tries_per_day": tries_day, "p_window": p_window, "p_day": p_day, "note": note}
        out["scenarios"].append(row)
        pw = "n/a" if p_window is None else f"{p_window:.6g} ({p_window*100:.4g} %)"
        log(f"- {name}: tries/window {tries_per_window if tries_per_window is not None else '-'}, "
            f"codes accepted {accepted}, tries/day {tries_day:,}")
        log(f"    P(success in one window) = {pw}")
        label = "P(success, total)       " if total_cap is not None else "P(success within a day)  "
        log(f"    {label}= {p_day:.6g} ({p_day*100:.4g} %)   [{note}]")

    scen("1 try per window, all day", 1, 1, "one guess every 30 s for 24 h")
    scen("3 tries per window, all day", 3, 1, "a few tries per window, no other limit")
    scen("3 tries per window, all day, +/-1 window accepted", 3, 3,
         "same, server also accepts the neighbouring windows")
    scen("No limit, 100 guesses/s", 100 * 30, 1, "assumption: 100 guesses per second, never blocked")
    scen("No limit, 100 guesses/s, +/-1 window accepted", 100 * 30, 3, "same, with +/-1 window")
    scen("No limit, 34,000 guesses/s", 34_000 * 30, 1,
         "34,000 x 30 = 1,020,000 tries per window: every code can be tried before it changes")
    scen("Lockout after 100 failures in total, +/-1 window accepted", None, 3,
         "NIST SP 800-63B cap: at most 100 consecutive failed tries on the account; value is the TOTAL chance, not per day",
         total_cap=100)
    scen("Lockout after 100 failures in total, exact window", None, 1, "same cap, exact window only; TOTAL chance",
         total_cap=100)
    return out


def main() -> None:
    log(f"totp_run.py  |  Python {sys.version.split()[0]}  |  stdlib only (hmac, hashlib, struct, base64)")
    log("No network access; RFC tables are read from the local copies in evidence/sources/.")
    log("")
    a = section_a()
    b = section_b()
    c = section_c()
    (HERE / "totp.json").write_text(json.dumps({"vectors": a, "example": b, "guessing": c}, indent=2) + "\n")
    (HERE / "run.log").write_text("\n".join(LOG_LINES) + "\n")
    print("\nwrote evidence/run.log and evidence/totp.json")


if __name__ == "__main__":
    main()
