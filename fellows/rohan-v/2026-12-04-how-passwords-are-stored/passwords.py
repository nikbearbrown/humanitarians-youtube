"""How Passwords Are Stored: a made-up website with 1,000 made-up accounts, stored four ways (plain text, a fast hash,
a fast hash with salt, a slow salted hash), then attacked with a guessing list, timed on this laptop.

DEFENSIVE / EDUCATIONAL: every account and password is invented here (word + number patterns from a small built-in
word list, plus some long random ones like a password manager makes). No real passwords, lists or breach data.

Every number the video shows or says comes from evidence/run.log / results.json:
  1. speeds on this laptop (one core, Python's hashlib): MD5, SHA-256, PBKDF2-HMAC-SHA256 at 600,000 rounds, scrypt
  2. unsalted: how many accounts share a fingerprint with someone else; salted: how many do
  3. the guessing attack: against unsalted SHA-256 (one pass for everybody), salted SHA-256 (one pass per account),
     and slow salted PBKDF2 (projected from its measured time per guess)
  4. what length does: search space for random passwords, and the time at the measured speeds
  5. what a stored record looks like; logging in = hash what was typed again and compare

    python passwords.py
"""
import hashlib
import json
import os
import string
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
LOG = []
PBKDF2_ROUNDS = 600_000          # OWASP's current figure for PBKDF2-HMAC-SHA256
SCRYPT = dict(n=2 ** 17, r=8, p=1, maxmem=256 * 1024 * 1024, dklen=32)


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


WORDS = ("maple river sunny tiger pepper ocean rocket bubble cookie dragon falcon garden harbor island jasper kitten "
         "lemon mango nova orbit panda quartz robin silver thunder violet winter yellow zebra amber blossom candle "
         "daisy echo forest galaxy honey indigo jungle karma lucky marble nectar olive pixel quest rainbow shadow "
         "summer turtle velvet willow coffee basket").split()
SUFFIX = ["", "1", "12", "123", "1234", "!", "2024", "2025", "2019", "07", "99", "01"]


def candidates():
    """The guessing list: word + suffix, with capitalised variants: the patterns people actually use."""
    out = []
    for w in WORDS:
        for s in SUFFIX:
            out.append(w + s)
            out.append(w.capitalize() + s)
    return out


def make_users(rng, n=1000):
    cand = candidates()
    # people pick popular patterns more often: a Zipf-like popularity over the list
    w = 1 / np.arange(1, len(cand) + 1) ** 0.9
    order = rng.permutation(len(cand))
    users = []
    for i in range(n):
        if rng.random() < 0.12:    # 12% use a password manager: 16 random characters
            pw = "".join(rng.choice(list(string.ascii_letters + string.digits + "!#$%&*+-=?@"), 16))
            kind = "random16"
        else:
            pw = cand[order[rng.choice(len(cand), p=w / w.sum())]]
            kind = "pattern"
        users.append({"user": f"user{i:04d}", "pw": pw, "kind": kind})
    return users


def rate(fn, seconds=2.0):
    n, t0 = 0, time.perf_counter()
    while time.perf_counter() - t0 < seconds:
        fn(n)
        n += 1
    return n / (time.perf_counter() - t0)


def human(sec):
    if sec < 1:
        return f"{sec * 1000:.0f} ms"
    for unit, s in (("years", 3.156e7), ("days", 86400), ("hours", 3600), ("minutes", 60)):
        if sec >= s:
            v = sec / s
            return f"{v:,.0f} {unit}" if v >= 10 else f"{v:,.1f} {unit}"
    return f"{sec:.1f} s"


def main():
    R = {}
    rng = np.random.default_rng(20261204)
    log("Passwords run, 2026-12-04 · a made-up site: 1,000 made-up accounts, nothing real")

    # 1. speeds
    md5 = rate(lambda i: hashlib.md5(b"maple2019" + i.to_bytes(4, "little")).digest())
    sha = rate(lambda i: hashlib.sha256(b"maple2019" + i.to_bytes(4, "little")).digest())
    salt = os.urandom(16)
    t0 = time.perf_counter()
    for i in range(3):
        hashlib.pbkdf2_hmac("sha256", b"maple2019", salt, PBKDF2_ROUNDS)
    pb = 3 / (time.perf_counter() - t0)
    t0 = time.perf_counter()
    for i in range(3):
        hashlib.scrypt(b"maple2019", salt=salt, **SCRYPT)
    sc = 3 / (time.perf_counter() - t0)
    R["rates"] = {"md5": round(md5), "sha256": round(sha), "pbkdf2_600k": round(pb, 2), "scrypt": round(sc, 2),
                  "sha_vs_pbkdf2": round(sha / pb), "md5_vs_pbkdf2": round(md5 / pb)}
    log(f"speed on this laptop (one core, Python hashlib): MD5 {md5:,.0f} guesses/s · SHA-256 {sha:,.0f}/s · "
        f"PBKDF2-HMAC-SHA256 x{PBKDF2_ROUNDS:,} {pb:.2f}/s · scrypt (N=2^17, r=8, 128 MiB) {sc:.2f}/s")
    log(f"   the slow hash is {sha / pb:,.0f} times slower than SHA-256, {md5 / pb:,.0f} times slower than MD5")

    # 2. the site's users, stored four ways
    users = make_users(rng)
    kinds = Counter(u["kind"] for u in users)
    R["users"] = {"n": len(users), "pattern": kinds["pattern"], "random16": kinds["random16"]}
    log(f"accounts: {len(users)} ({kinds['pattern']} chose a word + number pattern, {kinds['random16']} use 16 random characters)")
    plain = Counter(u["pw"] for u in users)
    top = plain.most_common(3)
    R["top_plain"] = top
    unsalted = [hashlib.sha256(u["pw"].encode()).hexdigest() for u in users]
    c = Counter(unsalted)
    shared = sum(v for v in c.values() if v > 1)
    R["unsalted"] = {"distinct": len(c), "shared_accounts": shared, "shared_pct": round(shared / len(users) * 100, 1),
                     "biggest_group": c.most_common(1)[0][1]}
    log(f"unsalted SHA-256: {len(c)} distinct fingerprints for {len(users)} accounts; {shared} accounts ({shared / len(users) * 100:.1f}%) "
        f"share a fingerprint with someone; the biggest group is {c.most_common(1)[0][1]} accounts with one fingerprint")
    salts = [os.urandom(16) for _ in users]
    salted = [hashlib.sha256(s + u["pw"].encode()).hexdigest() for s, u in zip(salts, users)]
    cs = Counter(salted)
    R["salted"] = {"distinct": len(cs), "shared_accounts": sum(v for v in cs.values() if v > 1)}
    log(f"salted SHA-256 (16 random bytes per account): {len(cs)} distinct fingerprints; accounts sharing one: {R['salted']['shared_accounts']}")
    # the record a careful site stores (made-up user)
    s0 = salts[0]
    rec = hashlib.pbkdf2_hmac("sha256", users[0]["pw"].encode(), s0, PBKDF2_ROUNDS)
    R["record"] = {"user": users[0]["user"], "algo": f"pbkdf2_sha256${PBKDF2_ROUNDS}", "salt": s0.hex(), "hash": rec.hex()}
    ok = hashlib.pbkdf2_hmac("sha256", users[0]["pw"].encode(), s0, PBKDF2_ROUNDS) == rec
    bad = hashlib.pbkdf2_hmac("sha256", (users[0]["pw"] + "x").encode(), s0, PBKDF2_ROUNDS) == rec
    R["login"] = {"right": ok, "wrong": bad}
    log(f"a stored record: {users[0]['user']} · pbkdf2_sha256${PBKDF2_ROUNDS} · salt {s0.hex()[:16]}… · hash {rec.hex()[:16]}…")
    log(f"logging in hashes what you type with the stored salt and compares: right password -> {ok}, one letter off -> {bad}")
    # one letter changes everything
    h1, h2 = hashlib.sha256(b"maple2019").hexdigest(), hashlib.sha256(b"maple2018").hexdigest()
    diffbits = bin(int(h1, 16) ^ int(h2, 16)).count("1")
    R["avalanche"] = {"a": h1, "b": h2, "bits_changed": diffbits}
    log(f"one character changed (maple2019 -> maple2018): {diffbits} of 256 fingerprint bits flip")

    # 3. the guessing attack (the attacker has the stolen table and a guessing list)
    cand = candidates()
    R["guess_list"] = len(cand)
    log(f"attack: a guessing list of {len(cand)} common patterns (word + number), tried in order")
    t0 = time.perf_counter()
    table = {hashlib.sha256(g.encode()).hexdigest(): g for g in cand}
    cracked_u = sum(1 for h in unsalted if h in table)
    t_u = time.perf_counter() - t0
    t0 = time.perf_counter()
    cracked_s = 0
    for s, h in zip(salts, salted):
        for g in cand:
            if hashlib.sha256(s + g.encode()).hexdigest() == h:
                cracked_s += 1
                break
    t_s = time.perf_counter() - t0
    tries_s = 0
    for s, u in zip(salts, users):        # count the guesses the salted attack needed (for the slow-hash projection)
        idx = cand.index(u["pw"]) + 1 if u["pw"] in cand else len(cand)
        tries_s += idx
    t_slow = tries_s / pb
    R["attack"] = {"unsalted": {"cracked": cracked_u, "seconds": round(t_u, 3), "hashes": len(cand)},
                   "salted_fast": {"cracked": cracked_s, "seconds": round(t_s, 2), "hashes": tries_s},
                   "salted_slow": {"projected_seconds": round(t_slow), "projected": human(t_slow), "hashes": tries_s}}
    log(f"   unsalted SHA-256: {cracked_u}/{len(users)} accounts cracked in {human(t_u)} ({len(cand)} hashes: one pass covers everybody)")
    log(f"   salted SHA-256:   {cracked_s}/{len(users)} cracked in {human(t_s)} ({tries_s:,} hashes: every account needs its own pass)")
    log(f"   salted PBKDF2 x{PBKDF2_ROUNDS:,}: the same {tries_s:,} guesses at {pb:.2f}/s would take {human(t_slow)} on this laptop")
    log(f"   never cracked by the list: the {kinds['random16']} random 16-character passwords")

    # 4. length (random passwords; time to try every possibility at the measured speeds)
    R["length"] = []
    log("length: random passwords, time to try every possibility on this laptop at the speeds above")
    for label, alpha, L in (("8 lowercase", 26, 8), ("8 any keyboard", 95, 8), ("12 lowercase", 26, 12), ("16 lowercase", 26, 16)):
        space = alpha ** L
        row = {"label": label, "space": float(space), "sha256": human(space / sha), "pbkdf2": human(space / pb)}
        R["length"].append(row)
        log(f"   {label:15s} {space:.2e} possibilities · SHA-256 {row['sha256']} · PBKDF2 {row['pbkdf2']}")

    scene = {"results": R, "users_sample": [{"user": u["user"], "pw": u["pw"], "sha": h[:12], "salted": s.hex()[:8] + "…" + sh[:8]}
                                            for u, h, s, sh in list(zip(users, unsalted, salts, salted))[:40]],
             "groups": [[k[:12], v] for k, v in c.most_common(12)]}
    (EV / "scene.json").write_text(json.dumps(scene), encoding="utf-8")
    (EV / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    (EV / "run.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
