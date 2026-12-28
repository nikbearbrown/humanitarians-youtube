#!/usr/bin/env python3
"""replay_test.py — a toy replay traffic test, run end to end on a laptop.

WHAT IT TESTS. The Netflix post ("Migrating Critical Traffic At Scale with No Downtime,
Part 1", May 2023) says three things about comparing production and replay responses:

  1. Correct answers still differ: "if some fields in the responses are timestamps, those
     will differ", "unsorted lists", and intentional changes ("a field that was a list in
     the original path is represented as key-value pairs in the new path"). So responses
     are NORMALIZED before the diff.
  2. Dependency data can change between the two calls (its example: the set of streams
     for a title, which changes when "a new language" or "a new encode" is added). A
     LINEAGE (data versions or checksums of every dependency) is recorded with each
     response, and pairs whose lineages differ are discarded as noise.
  3. Real traffic reaches "infrequently used input combinations and edge cases".

This script builds a toy version of the post's own playback example and checks whether
those steps do what the post says: remove the noise and leave the real bug.

THE TOY. Nothing here is Netflix's code or data.
  - a catalog of 200 titles; each lists its video encodes and audio languages
  - 10,000 "production" requests (title, device), popular titles and devices far more
    common than rare ones (Zipf-like weights, fixed seed)
  - OLD service: picks the encodes the device can play, returns sorted lists, a
    timestamp, and its lineage (a checksum of the title's catalog entry)
  - NEW service: a rewrite. Lists come back unsorted, audio is now key-value pairs
    (an intentional change), its own timestamp, and ONE planted bug: its device table
    was not fully ported, so one rare old TV ("tv-2014") is treated as able to play
    every codec.
  - the replay service re-sends the logged requests 30-90 simulated minutes later; in
    between, 8 titles gain a new language or a new encode; a few replays are lost
  - analysis, as in the post's figure: join by request id, check lineage, normalize,
    diff, record mismatches, record a summary

Run:  python3 -I replay_test.py > replay_test.out
Deterministic (seed 1211): the same numbers every run.
"""
import hashlib
import json
import platform
import random
import sys
from collections import Counter

SEED = 1211
N_REQUESTS = 10_000
N_TITLES = 200
LOST_REPLAYS = 0.004          # the replay stream drops ~0.4% of requests

rng = random.Random(SEED)

ENCODES = ["avc-480p", "avc-1080p", "hevc-1080p", "hevc-4k", "av1-1080p", "av1-4k"]
LANGS = ["en", "es", "fr", "de", "ja", "ko", "pt-BR", "hi", "it", "tr"]

# device -> codecs it can decode, max height. Weights: how often it appears in traffic.
DEVICES = {
    "phone-ios":     ({"avc", "hevc"}, 1080, 30),
    "phone-android": ({"avc", "hevc", "av1"}, 1080, 28),
    "browser":       ({"avc", "av1"}, 1080, 16),
    "tv-2022":       ({"avc", "hevc", "av1"}, 2160, 12),
    "tablet":        ({"avc", "hevc"}, 1080, 7),
    "tv-2019":       ({"avc", "hevc"}, 2160, 4),
    "console":       ({"avc", "hevc"}, 2160, 2.5),
    "set-top-box":   ({"avc"}, 1080, 0.35),
    "tv-2014":       ({"avc"}, 1080, 0.15),   # the rare one
}
# The rewrite's device table: ported by hand, and tv-2014 was missed.
NEW_DEVICE_TABLE = {k: v[:2] for k, v in DEVICES.items() if k != "tv-2014"}
NEW_DEFAULT = ({"avc", "hevc", "av1"}, 2160)   # "unknown device: assume a modern one"


def height(enc):
    return 2160 if enc.endswith("4k") else int(enc.split("-")[1].rstrip("p"))


def make_catalog():
    cat = {}
    for t in range(N_TITLES):
        encs = ["avc-480p", "avc-1080p"] + [e for e in ENCODES[2:] if rng.random() < 0.55]
        langs = ["en"] + [l for l in LANGS[1:] if rng.random() < 0.35]
        cat[f"t{t:03d}"] = {"encodes": encs, "audio": langs}
    return cat


def lineage(entry):
    return hashlib.sha1(json.dumps(entry, sort_keys=True).encode()).hexdigest()[:10]


def old_service(req, entry, now):
    codecs, max_h = DEVICES[req["device"]][:2]
    video = sorted(e for e in entry["encodes"] if e.split("-")[0] in codecs and height(e) <= max_h)
    return {"title": req["title"], "video": video, "audio": sorted(entry["audio"]),
            "generated_at": now, "lineage": lineage(entry)}


def new_service(req, entry, now):
    codecs, max_h = NEW_DEVICE_TABLE.get(req["device"], NEW_DEFAULT)   # <- the planted bug
    video = [e for e in reversed(entry["encodes"]) if e.split("-")[0] in codecs and height(e) <= max_h]
    audio = {l: {"default": l == "en"} for l in reversed(entry["audio"])}   # list -> key-value
    return {"title": req["title"], "video": video, "audio": audio,
            "generated_at": now, "lineage": lineage(entry)}


def normalize(resp, side):
    r = dict(resp)
    r.pop("generated_at")                       # timestamps always differ
    r.pop("lineage")                            # compared separately
    r["video"] = sorted(r["video"])             # unsorted lists
    if side == "replay":                        # simulate the intended change back
        r["audio"] = sorted(r["audio"].keys())
    else:
        r["audio"] = sorted(r["audio"])
    return r


def main():
    catalog = make_catalog()
    titles = list(catalog)
    t_weights = [1 / (i + 1) ** 0.9 for i in range(N_TITLES)]          # popular titles first
    dev_names = list(DEVICES)
    d_weights = [DEVICES[d][2] for d in dev_names]

    # production traffic over a simulated 6-hour window (seconds)
    reqs = []
    for i in range(N_REQUESTS):
        reqs.append({"id": f"r{i:05d}", "title": rng.choices(titles, t_weights)[0],
                     "device": rng.choices(dev_names, d_weights)[0],
                     "t": rng.uniform(0, 6 * 3600)})
    reqs.sort(key=lambda r: r["t"])

    # catalog changes during the window: 8 titles, each at one moment
    changed = rng.sample(titles[:60], 8)
    changes = {}
    for t in changed:
        when = rng.uniform(3600, 5 * 3600)
        if rng.random() < 0.5:
            add = ("audio", next(l for l in LANGS if l not in catalog[t]["audio"]))
        else:
            add = ("encodes", next((e for e in ENCODES if e not in catalog[t]["encodes"]), "av1-4k"))
        changes[t] = (when, add)

    def entry_at(title, ts):
        e = json.loads(json.dumps(catalog[title]))
        if title in changes and ts >= changes[title][0]:
            field, val = changes[title][1]
            if val not in e[field]:
                e[field].append(val)
        return e

    # production path: old service, logged
    prod = {r["id"]: old_service(r, entry_at(r["title"], r["t"]), round(r["t"], 3)) for r in reqs}
    # replay path: the dedicated service re-sends logged requests 30-90 min later
    replay = {}
    for r in reqs:
        if rng.random() < LOST_REPLAYS:
            continue
        ts = r["t"] + rng.uniform(30 * 60, 90 * 60)
        replay[r["id"]] = new_service(r, entry_at(r["title"], ts), round(ts, 3))

    # ---------------------------------------------------------------- analysis
    by_id = {r["id"]: r for r in reqs}
    joined = [i for i in prod if i in replay]                       # Join
    raw_mis = [i for i in joined if prod[i] != replay[i]]           # a raw diff, no cleaning
    norm_mis = [i for i in joined
                if normalize(prod[i], "prod") != normalize(replay[i], "replay")]
    lineage_diff = [i for i in joined if prod[i]["lineage"] != replay[i]["lineage"]]
    compared = [i for i in joined if i not in set(lineage_diff)]    # Check Lineage
    final_mis = [i for i in compared
                 if normalize(prod[i], "prod") != normalize(replay[i], "replay")]
    matches = len(compared) - len(final_mis)

    print("# replay_test.py — toy replay traffic test (not Netflix code or data)")
    print(f"# python {platform.python_version()} on {platform.system()} {platform.machine()}, seed {SEED}")
    print(f"# {N_REQUESTS} production requests, {N_TITLES} titles, {len(DEVICES)} device types")
    print()
    print("## traffic mix (requests per device)")
    dev_count = Counter(by_id[i]["device"] for i in by_id)
    for d in dev_names:
        print(f"  {d:14} {dev_count[d]:5}")
    print()
    print("## catalog changes during the replay window")
    for t, (when, (field, val)) in sorted(changes.items(), key=lambda kv: kv[1][0]):
        print(f"  {t}  +{field}:{val}  at {when/3600:.2f} h")
    print()
    print("## summary")
    print(f"  production responses   {len(prod)}")
    print(f"  replay responses       {len(replay)}")
    print(f"  joined by request id   {len(joined)}")
    print(f"  lineage differs        {len(lineage_diff)}  (discarded)")
    print(f"  compared               {len(compared)}")
    print(f"  matches                {matches}")
    print(f"  mismatches             {len(final_mis)}")
    print(f"  match rate             {matches / len(compared):.4f}")
    print()
    print("## mismatches at each step (of joined pairs)")
    print(f"  raw diff               {len(raw_mis)}")
    print(f"  after normalizing      {len(norm_mis)}")
    print(f"  after lineage check    {len(final_mis)}")
    print()
    print("## what the normalized-but-unfiltered mismatches are")
    lin = set(lineage_diff)
    print(f"  lineage differs        {sum(1 for i in norm_mis if i in lin)}")
    print(f"  same lineage           {sum(1 for i in norm_mis if i not in lin)}")
    print()
    print("## the mismatches left after the lineage check, by device")
    for d, n in Counter(by_id[i]["device"] for i in final_mis).most_common():
        print(f"  {d:14} {n:5}   (of {dev_count[d]} requests from this device)")
    print()
    if final_mis:
        i = final_mis[0]
        print("## first remaining mismatch, normalized")
        print(f"  request   {json.dumps({k: by_id[i][k] for k in ('id', 'title', 'device')})}")
        print(f"  prod      {json.dumps(normalize(prod[i], 'prod'))}")
        print(f"  replay    {json.dumps(normalize(replay[i], 'replay'))}")
    # self-checks
    assert matches + len(final_mis) == len(compared)
    assert len(compared) + len(lineage_diff) == len(joined)
    assert len(joined) <= min(len(prod), len(replay))
    assert set(final_mis) <= set(norm_mis) <= set(raw_mis)
    assert all(by_id[i]["device"] == "tv-2014" for i in final_mis), "only the planted bug should remain"
    print()
    print("self-checks passed")


if __name__ == "__main__":
    sys.exit(main())
