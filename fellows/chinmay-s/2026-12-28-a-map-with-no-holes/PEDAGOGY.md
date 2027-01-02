# PEDAGOGY.md — A Map With No Holes (GATE P)

**Reel:** `hai-a-map-with-no-holes` · 11 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch variational autoencoder notebook — soft blobs on a 16 × 16
grid controlled by exactly three hidden factors, a plain autoencoder and a VAE given
the same 8-number bottleneck, a 2D latent, and a β sweep. NumPy only.

---

## 1. This reel teaches

Variational autoencoders: what the one change buys, what it costs, and where turning
it up starts doing damage.

The reel is built around an inversion a child can hold onto: **the sharper copier is
the one that cannot draw, and those are the same fact.**

- The plain autoencoder rebuilds more accurately — pixel error **0.0026** against
  **0.0086**, about three times better.
- And it cannot invent anything. Random codes decode to **0.072** from the nearest real
  picture, against the VAE's **0.023** — and that is after the notebook gives it every
  advantage, fitting the fairest Gaussian it can to the autoencoder's own codes.
- Because nobody ever told it to be tidy, its codes clump, leaving gaps the decoder was
  never trained on. The VAE's one change — a cloud instead of a point, pulled toward the
  middle — makes the clouds overlap and fills the gaps in.

Then the dial. At β = 4 each of the three true factors gets its own latent dimension
(**0.99 / 0.99 / 0.96**). At β = 8 the model **abandons size entirely** (0.35) while
keeping both positions, and the rebuild error roughly doubles again. The dial has a
cliff on it, not a slope.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**10 assertions**, eight of which encode the argument rather than a value:

```python
assert AE_ERR < VAE_ERR                       # the plain one really IS the sharper copier
assert AE_DIST > 2 * VAE_DIST                 # ...and is far worse at inventing
assert min(B4["corrs"]) > min(B1["corrs"])    # squeezing harder tidies the dials
assert min(B4["corrs"]) > 0.95                # at beta 4 every factor gets one
assert B8["corrs"][2] < 0.5                   # ← at beta 8 SIZE is abandoned
assert B8["corrs"][0] > 0.9 and B8["corrs"][1] > 0.9     # while position survives
assert B8["err"] > 2 * B1["err"]              # and the copy gets much worse
assert B4["err"] > B1["err"]                  # tidiness is never free
assert FACTORS[DROPPED] == "size"             # the dropped factor is the one we name
```

`DROPPED` is computed as the factor whose correlation falls furthest from β = 4 to
β = 8, and then asserted to be `"size"` — so if a rerun ever dropped a different
factor, the build fails rather than the narration quietly becoming wrong.

### A weaker-provenance note, deliberately kept off screen

The notebook's most charming result — that at β = 1 the VAE switched on **exactly 3 of
its 8 dimensions**, one per true factor, unprompted — is computed inside a chart legend
(`(kl > 0.1).sum()`) and stated in the notebook's prose. It is **not** in any recorded
stream output, so it cannot be parsed the way every other figure here is.

The build therefore does two things and no more: it asserts the claim is still present
in the notebook's markdown, and cross-checks that the number matches the factor count
and the bottleneck size it parsed from the source. **The reel does not put that number
on a card or in the narration.** The disentanglement story on screen is built entirely
from the recorded β table, which carries the same argument with full provenance. This
is the one figure in the batch that would have been transcribed rather than parsed, and
the decision was to drop it rather than to lower the standard for it.

**Values on screen:** bottleneck **8** numbers for **3** true factors · pixel error
plain **0.0026** / tidy **0.0086** · distance from the nearest real picture, plain
**0.072** / tidy **0.023** · β sweep **1.0 / 4.0 / 8.0** → rebuild error **0.0089 /
0.0222 / 0.0497**, best single-dimension correlations **0.90, 0.90, 0.78** /
**0.99, 0.99, 0.96** / **0.97, 0.97, 0.35**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| the encoder / bottleneck | squeeze a picture down to a handful of numbers |
| the decoder | build the picture back out of just those numbers |
| known generative factors | only three things ever change: across, up, size |
| why an autoencoder can't sample | its codes clump, leaving gaps it never learned to build from |
| q(z\|x) as a distribution | each picture gets a little cloud, not an exact spot |
| the KL term toward N(0, I) | every cloud must sit near the middle and be about the same size |
| an aggregate posterior with no holes | the clouds overlap, so there is nowhere meaningless to land |
| the reconstruction / KL tension | two jobs that fight: tell pictures apart, stay tidy |
| blurry VAE samples | it must rebuild from a wobbling code, so it copies slightly worse |
| β-VAE and disentanglement | turn the dial up and each thing gets its own number |
| posterior collapse | at eight, it stops describing size at all |
| latent diffusion | the slow work happens in the squeezed space, not in pixels |

## 4. Honesty notes

- **The autoencoder is given the fairest possible shot at generating.** The notebook does
  not sample it from N(0, I); it fits a Gaussian to the autoencoder's own codes and
  samples that. The reel says so — *"and that is after giving the first one every
  advantage we can"* — so the 0.072 is not a straw man.
- **Two different pixel-error figures appear, from two different runs.** B04 uses the
  test-set errors (0.0026 / 0.0086, from the head-to-head training) while B05 uses the
  β-sweep's own β = 1 error (0.0089, a separate run with a different seed). Both are the
  notebook's recorded outputs; they are close, and the reel never subtracts one from the
  other or presents them as the same measurement.
- **"About three times the error" in B04** is 0.0086 ÷ 0.0026 = 3.3, computed from the
  parsed values and rounded against the reel's own argument, not in its favour.
- **Disentanglement is not a guaranteed property, and the data here is unusually kind.**
  Three clean, independent, continuous factors is about the easiest case there is.
  Published work (Locatello et al., 2019) shows it cannot be reliably achieved without
  inductive bias or supervision, and is strongly seed-dependent. The reel presents β = 4
  as what happened here, not as what happens.
- **The β = 8 result is reported as a cliff, which is what the single sweep shows.** With
  three β values the reel cannot claim to know where the edge is, only that there is one
  between 4 and 8. The narration says "it has a cliff on it", never "the cliff is at
  seven".
- **The latent-diffusion beat (B07) carries no figures.** It is a statement card about
  where the idea is used; this notebook measured nothing about Stable Diffusion.
- **The scatter plots in B02 are drawn, not plotted from the notebook's arrays.** They
  are schematics of "clumpy with gaps" against "one round region", and they carry no
  axes or numbers; the two figures underneath them (0.072 and 0.023) are parsed. Every
  numeric readout in the reel comes from a recorded output.

## 5. Why this notebook was worth a reel

Most VAE explanations lead with the architecture and treat blurriness as an apology.
This one makes the trade the subject: it measures the plain autoencoder winning at
copying, measures it failing at the only job that matters here, and shows that the
second fact is caused by the first. Then it keeps turning the dial past the setting
where everything looks designed, and publishes the setting where its own idea breaks.
That last move is what B09 asks the viewer to copy.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
