#!/usr/bin/env python3
"""Author beat_sheet.json for hai-a-map-with-no-holes — kid-friendly
variational autoencoder cut.

Subject: a from-scratch VAE notebook. Soft blobs on a 16x16 grid controlled by
exactly three hidden factors, a plain autoencoder and a VAE given the same
8-number bottleneck, then a beta sweep. This reel TEACHES.

The spine is that the sharper copier is the useless one, and that those are
the same fact:

  - The plain autoencoder rebuilds more accurately (pixel error 0.0026 against
    0.0086) and still cannot draw anything new: its random draws land 0.072
    from the nearest real picture, against the VAE's 0.023 — and that is with
    the fairest Gaussian the notebook can fit to its own codes.
  - Turning the tidiness up has a sweet spot AND a cliff. At beta 4 every
    factor gets its own dial (0.99 / 0.99 / 0.96). At beta 8 size is simply
    abandoned (0.35) and the rebuild error roughly doubles again.

Provenance note: the "exactly 3 of 8 dimensions switched on" result lives in
the notebook's own prose and in a chart legend, not in a recorded stream
output. This script therefore asserts the claim is present in the notebook
text AND cross-checks it against the recorded beta table, and the reel builds
its on-screen dial story from the recorded correlations rather than putting
the unparsed count on a card. See PEDAGOGY.md section 3.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\sssss\vae_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidSqueezeAndRebuild", "KidHolesInTheMap", "KidCloudNotPoint",
         "KidTidinessDial", "KidVAEBoard", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])
SRC = "\n".join("".join(c.get("source", [])) for c in nb["cells"])
PROSE = "\n".join("".join(c.get("source", [])) for c in nb["cells"]
                  if c.get("cell_type") == "markdown")


def one(pattern, name, cast=str, hay=None):
    m = re.search(pattern, hay if hay is not None else ALL, re.M)
    assert m, f"could not parse {name}"
    return cast(m.group(1).replace(",", ""))


# ── the two models, same bottleneck ───────────────────────────────────────
AE_ERR = one(r"autoencoder ([\d.]+), VAE [\d.]+", "autoencoder pixel error", float)
VAE_ERR = one(r"autoencoder [\d.]+, VAE ([\d.]+)", "VAE pixel error", float)
AE_DIST = one(r"lower = more realistic\): autoencoder ([\d.]+)", "autoencoder draw distance", float)
VAE_DIST = one(r"lower = more realistic\): autoencoder [\d.]+, VAE ([\d.]+)", "VAE draw distance", float)
Z_DIM = one(r"^ae = VAE\((\d+), variational=False", "bottleneck size", int, SRC)
FACTORS = re.findall(r'"([^"]+)"', one(r"^FACTORS = (\[[^\]]+\])", "factor names", str, SRC))
assert len(FACTORS) == 3, FACTORS

# ── the beta sweep ────────────────────────────────────────────────────────
BETAS = []
for m in re.finditer(r"^\s*([\d.]+)\s+([\d.]+)\s+x position ([\d.]+)\s+y position ([\d.]+)\s+"
                     r"size ([\d.]+)\s*$", ALL, re.M):
    BETAS.append({"beta": float(m.group(1)), "err": float(m.group(2)),
                  "corrs": [float(m.group(3)), float(m.group(4)), float(m.group(5))]})
assert len(BETAS) == 3, BETAS
B1, B4, B8 = BETAS

# ── the claim that lives in the notebook's prose, not in an output ───────
m = re.search(r"switched on \*\*exactly (\d+)\*\* of its (\d+) dimensions", PROSE)
assert m, "the active-dimension claim is no longer in the notebook's text"
ACTIVE_CLAIM, ACTIVE_OF = int(m.group(1)), int(m.group(2))
assert ACTIVE_CLAIM == len(FACTORS), (ACTIVE_CLAIM, FACTORS)
assert ACTIVE_OF == Z_DIM, (ACTIVE_OF, Z_DIM)

# ── assertions that encode the ARGUMENT, not just the values ─────────────
assert AE_ERR < VAE_ERR, (AE_ERR, VAE_ERR)       # the plain one really IS the sharper copier
assert AE_DIST > 2 * VAE_DIST, (AE_DIST, VAE_DIST)
#      ^ ...and is far worse at inventing, which is the whole point
assert min(B4["corrs"]) > min(B1["corrs"]), (B1, B4)       # squeezing harder tidies the dials
assert min(B4["corrs"]) > 0.95, B4                         # at beta 4 every factor gets one
assert B8["corrs"][2] < 0.5, B8                            # at beta 8 SIZE is abandoned
assert B8["corrs"][0] > 0.9 and B8["corrs"][1] > 0.9, B8   # while position survives
assert B8["err"] > 2 * B1["err"], (B1["err"], B8["err"])   # and the copy gets much worse
assert B4["err"] > B1["err"], (B1["err"], B4["err"])       # tidiness is never free
DROPPED = max(range(3), key=lambda i: B4["corrs"][i] - B8["corrs"][i])
assert FACTORS[DROPPED] == "size", FACTORS[DROPPED]

print(f"[nb] bottleneck {Z_DIM} numbers · factors {FACTORS}")
print(f"[nb] pixel error: plain {AE_ERR} · tidy {VAE_ERR}")
print(f"[nb] draw distance: plain {AE_DIST} · tidy {VAE_DIST}")
for b in BETAS:
    print(f"[nb] beta {b['beta']}: err {b['err']} corrs {b['corrs']}")
print(f"[nb] prose claim: exactly {ACTIVE_CLAIM} of {ACTIVE_OF} dimensions switched on")

B = []


def add(bid, act, text, pattern, props, motion="illustrate"):
    B.append({
        "beat_id": bid, "act": act, "narration_text": text,
        "shot": {"type": "GRAPHIC", "source": "remotion", "motion": motion,
                 "remotion": {"pattern": pattern, "props": props}},
        "estimated_duration_s": round(len(text.split()) / WPS, 1),
        "audio_file": f"mp3/beat-{bid}.mp3",
    })


def stmt(bid, act, text, eyebrow, headline, kicker="", motion="fade"):
    add(bid, act, text, "IdxStatement",
        {"eyebrow": eyebrow, "headline": headline, "kicker": kicker}, motion)


add("B00", "ASK",
    "Here is a machine that copies pictures nearly perfectly and cannot draw a single new one. "
    "This is Humanitarians AI. "
    "And here is a worse copier that can. Those two facts are the same fact, "
    "and that is what today is about.",
    "ClaudeComposerAsk",
    {"greeting": "The better copier cannot draw.", "topic": "A MAP WITH NO HOLES",
     "segment": "A Map With No Holes",
     "command": ("Explain variational autoencoders for children. Show me why a sharper copier "
                 "cannot invent anything, what one change fixes it, and where that change "
                 "starts doing damage."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["squeeze a picture down to a few numbers",
                "the gaps between them are the problem",
                "and tidying too hard throws something away"]},
    "type-on")

add("B01", "SQUEEZE",
    "Start with the simple version. "
    "You take a picture, squeeze it down through a narrow gap into a handful of numbers, "
    "and then build the picture back out of just those numbers. "
    "If the picture comes back right, those few numbers must have held everything that mattered. "
    "That is a very good way to find out what matters. "
    f"Our pictures are a soft blob on a small grid, and only three things ever change about them: "
    "how far across it is, how far up, and how big. "
    f"So three numbers would do. We give it {Z_DIM}, and we never tell it that three is the answer.",
    "KidSqueezeAndRebuild",
    {"eyebrow": "SQUEEZE, THEN REBUILD", "nFactors": len(FACTORS), "slots": Z_DIM},
    "illustrate")

add("B02", "HOLES",
    "Now ask it for something new. "
    "Not copy this picture. Make me one I have never shown you. "
    "You would think you just make up some numbers and build a picture out of those. "
    "And it does not work, and the reason is worth seeing. "
    "When it chose where to put each picture's numbers, nobody told it to be tidy, "
    "so it bunched them into clumps with big empty regions in between. "
    "Make up a number and you land in an empty region, "
    "somewhere it has never once been asked to build anything, "
    "and what comes out is a smudge, or two blobs, or nothing much at all. "
    f"Measured against the nearest real picture, its inventions sit {AE_DIST} away. "
    f"The tidy version we are about to build sits at {VAE_DIST}. "
    "And that is after giving the first one every advantage we can.",
    "KidHolesInTheMap",
    {"eyebrow": "NOW DRAW ME A NEW ONE", "aeDist": f"{AE_DIST}", "vaeDist": f"{VAE_DIST}"},
    "illustrate")

add("B03", "CLOUD",
    "The fix is one change, and it is small enough to say in a sentence. "
    "Instead of giving each picture one exact spot on the map, give it a little cloud. "
    "Somewhere around here, give or take this much. "
    "Then insist that every cloud sits near the middle of the map and is about the same size. "
    "And now watch what that does. "
    "The clouds have to spread out to overlap each other, "
    "and once they overlap there is nowhere left to land that no picture has ever covered. "
    "The holes are gone, because the clouds filled them in. "
    "That is the entire idea. Everything else is working out how to train it.",
    "KidCloudNotPoint",
    {"eyebrow": "ONE CHANGE",
     "tax": ("and it costs something: it must now rebuild from a blurry, "
             "wobbling code instead of an exact one")},
    "illustrate")

add("B04", "COST",
    "Which brings us to the bill, because there is one. "
    "The tidy one is now doing two jobs that fight each other. "
    "Rebuild the picture properly, which wants the clouds small and far apart so it can tell them "
    "apart. And stay tidy, which wants them big and overlapping. "
    f"So it copies slightly worse. {VAE_ERR} against {AE_ERR}, about three times the error. "
    "That is why pictures from these things have a reputation for being a bit soft. "
    "It is not a bug anybody failed to fix. It is what was paid for being able to draw at all.",
    "KidVAEBoard",
    {"eyebrow": "WHAT THE TIDINESS COSTS",
     "rows": [
         {"label": "copying a picture it was shown", "plain": f"{AE_ERR}",
          "tidy": f"{VAE_ERR}", "winner": "plain", "delay": 70},
         {"label": "inventing one it was never shown", "plain": f"{AE_DIST}",
          "tidy": f"{VAE_DIST}", "winner": "tidy", "delay": 230},
     ]},
    "stagger")

add("B05", "DIAL",
    "And since tidiness is a thing you pay for, somebody sensibly asked: what if we pay more? "
    "There is a dial. Turn it up and the clouds get squeezed harder. "
    "At the normal setting, the three real things are each smeared over a couple of numbers. "
    f"How far across tracks at {B1['corrs'][0]}, and size only manages {B1['corrs'][2]}. "
    "Turn it to four and something lovely happens. "
    f"Each of the three gets its own number, almost perfectly. {B4['corrs'][0]}, "
    f"{B4['corrs'][1]}, and {B4['corrs'][2]}. "
    "One dial for across, one for up, one for size, and nobody ever told it there were three things. "
    f"The copy gets worse, {B4['err']} against {B1['err']}, but look what you bought. "
    "Now turn it to eight.",
    "KidTidinessDial",
    {"eyebrow": "HOW TIDY IS TOO TIDY?",
     "factors": ["across", "up", "size"],
     "rows": [
         {"beta": f"{b['beta']:g}", "err": f"{b['err']}", "corrs": b["corrs"],
          "delay": 60 + i * 180,
          "verdict": ("each thing smeared over several numbers" if i == 0
                      else "one number each \u2014 the sweet spot" if i == 1
                      else "size abandoned entirely"),
          "sweet": i == 1, "dropped": DROPPED if i == 2 else -1}
         for i, b in enumerate(BETAS)]},
    "stagger")

add("B06", "CLIFF",
    "At eight, across and up are still fine. "
    f"And size has fallen to {B8['corrs'][2]}, which is barely better than guessing. "
    "It did not get worse at describing size. It stopped describing size at all. "
    "It decided that keeping track of how big the blob is was not worth what it costs, "
    "and dropped it. "
    f"The copy error roughly doubles again, to {B8['err']}. "
    "And this has a name, because it happens to real systems and it is a genuine nuisance: "
    "the machine switching off a part of itself that it actually needed. "
    "The dial does not degrade gently. It has a cliff on it.",
    "KidVAEBoard",
    {"eyebrow": "THE CLIFF",
     "leftHead": "tidiness 4", "rightHead": "tidiness 8",
     "rows": [
         {"label": "how well one number tracks “how far across”",
          "plain": f"{B4['corrs'][0]}", "tidy": f"{B8['corrs'][0]}", "winner": "plain", "delay": 60},
         {"label": "how well one number tracks “how big”",
          "plain": f"{B4['corrs'][2]}", "tidy": f"{B8['corrs'][2]}", "winner": "plain", "delay": 200},
         {"label": "error when copying a picture", "plain": f"{B4['err']}",
          "tidy": f"{B8['err']}", "winner": "plain", "delay": 340},
     ]},
    "stagger")

stmt("B07", "WHERE",
     "And this is not a toy, which surprised me. "
     "The big picture-making systems you have heard of do not work on pictures at all. "
     "They squeeze every picture down with one of these first, "
     "do all the slow expensive work in that small tidy space, "
     "and only unfold it back into a picture at the very end. "
     "The map with no holes is the floor the rest of it is built on.",
     "IT IS UNDER THE FAMOUS ONES", "The slow work happens in the squeezed space, not in pixels.",
     "which is why they can make big pictures at a sensible price")

add("B08", "VERDICT",
    "All of it on one card. "
    "A copier with gaps in its map, one change that fills the gaps in, "
    "and a dial that buys you meaning and then takes something away if you lean on it. "
    "What I would keep is the shape of the thing. "
    "The sharper copier was the one that could not draw. "
    "Being worse at the obvious job was the price of being able to do the interesting one.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "A map with no holes",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The setup: blobs with exactly {len(FACTORS)} things changing \u2014 across, up, size \u2014 squeezed into {Z_DIM} numbers.",
         f"The plain squeezer copies better: pixel error {AE_ERR} against {VAE_ERR}.",
         f"And it cannot invent: made-up codes land {AE_DIST} from any real picture, against {VAE_DIST}.",
         "Why: its codes clump, leaving gaps it was never trained to build anything from.",
         "The change: give each picture a cloud instead of a point, and make every cloud sit near the middle. The clouds fill the gaps.",
         f"Turn tidiness to 4 and each thing gets its own dial: {B4['corrs'][0]}, {B4['corrs'][1]}, {B4['corrs'][2]}. Copy error {B1['err']} \u2192 {B4['err']}.",
         f"Turn it to 8 and size is abandoned: {B8['corrs'][2]}, with copy error {B8['err']}. The dial has a cliff, not a slope."]},
    "stagger")

add("B09", "YOURTURN",
    "Your turn. The easy version of this story stops at the sweet spot, "
    "where every dial means one thing and it all looks designed. "
    "Whoever wrote this kept turning and published the setting where their own idea breaks. "
    "So when you find the setting that makes your thing look best, "
    "do not stop there. Keep going until it falls over, and show people where the edge is. "
    "That is more useful than the best number you found.",
    "ClaudeComposerAsk",
    {"greeting": "Keep turning until it breaks.", "topic": "FIND THE CLIFF",
     "segment": "Your turn",
     "command": "I found the setting where my thing looks best. Where is the setting where it falls apart?",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["find the setting that looks best",
                "then keep turning the dial past it",
                "and publish where the edge is"]},
    "type-on")

add("B10", "OUTRO",
    "A map with no holes. If you like an idea that is honest about what it gave up, subscribe. "
    "Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "A Map With No Holes", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "A Map With No Holes",
        "slug": "hai-a-map-with-no-holes",
        "built": "2026-12-28",
        "brand": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch variational autoencoder notebook. "
                 "TEACHES \u2014 the spine is that the SHARPER copier is the one that cannot "
                 "draw (pixel error 0.0026 against 0.0086, invention distance 0.072 against "
                 "0.023) and that those are the same fact; then that the tidiness dial has a "
                 "sweet spot (beta 4: 0.99/0.99/0.96) AND a cliff (beta 8 abandons size at "
                 "0.35). 10 assertions, eight of which encode the argument. The "
                 "'exactly 3 of 8 dimensions' result is notebook PROSE, not a recorded output "
                 "\u2014 asserted and cross-checked but kept off the cards; see PEDAGOGY.md. "
                 "NO INDIVIDUAL NAMED. Bella."),
        "tags": ["variational autoencoder", "VAE", "beta-VAE", "latent space",
                 "disentanglement", "posterior collapse", "generative models",
                 "latent diffusion", "explain like I'm ten", "kids", "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
assert not hits, f"NAME CHECK FAILED: {hits}"
print("NAME CHECK: CLEAN")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
