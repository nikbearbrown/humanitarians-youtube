# FACTCHECK — Ep. 24, *Bring It Aboard.*

Every figure spoken or shown is either **computed by this reel's own code**
or **cited** (the two real systems). Nothing is restated by hand: `scenes.py`
imports `assets/crewq.py` at render time and draws every chart from it.

```
python -I assets/crewq.py         # the three-way budget, printed
python -I assets/check_crew.py    # ten asserted claims
```

---

## F1 — Three kinds of input, kept apart on purpose

- **Physics** (light-time over known distances) — standard values.
- **Assumptions** about a crew day — named as assumptions on screen (B05).
- **Cited facts** about CIMON and Callisto — what their builders published
  about *where the processing happened*, nothing about how well they worked.

## F2 — Light-time · C1, C2

`R = 2d / c`, c = 299,792.458 km/s.

| Path | One way | R | Spoken / shown |
|---|---|---|---|
| Station, via a relay in GEO (2 × 35,786 km) | 71,572 km | **0.48 s** | "half a second" — a **lower bound**; ground networks add more |
| Moon, mean | 384,400 km | **2.56 s** | "two and a half" |
| Mars, closest possible | 54.6 M km | **6.1 min** | shown in B03 |
| Mars, near conjunction | 401 M km | **44.6 min** | "up to forty five minutes" |

C2 asserts light is under 1% of the ground's 300 s near Earth, and 8.9× it
at Mars-farthest.

## F3 — The budget

```
ask the ground       W = n (R + T)
brain on Earth       W = n [ f (R + t_a) + (1 - f)(R + T) ]
brain aboard         W = n [ f t_a + (1 - f)(R + T) ]
```

B05 shows the third, typeset with italic variables, upright operators and a
real subscript. Its terms are checked against `crewq.w_aboard()` by C4–C6.

## F4 — Assumptions, and that the claim does not rest on them · C9

n = 20 questions a day · f = 0.9 lookups · t_a = 15 s · T = 5 min. **None is
a measured mission figure** and B05 says "assumed". C9 sweeps f ∈
{0.6 … 0.95}, T ∈ {1 … 15 min}, t_a ∈ {5 … 60 s} — 100 combinations:

- brain aboard saves **≥ 59%** of the wait at Mars-farthest,
- brain on Earth saves **≤ 24%**,
- at the station the two differ by **≤ 9 s** a day.

The first draft asserted "≤ 20%"; the sweep found 23.8% (f = 0.95, T = 15
min, t_a = 5 s). The bound was moved to what the sweep measured.

## F5 — The station · C3, C4, C10 (B06)

Ask the ground **100.2 min**; brain on Earth **14.7 min**; brain aboard
**14.5 min**. Difference **8.6 s**, spoken as "nine seconds". C10: at four
times the light-time bound the difference is still 34 s a day.

## F6 — Mars-farthest · C5 (B07)

Ask the ground **16.53 h** ("sixteen and a half"); brain on Earth **15.10 h**
("fifteen"); brain aboard **1.73 h** ("one point seven").

## F7 — Where the 1.7 hours go · C6 (B08)

18 lookups × 15 s = **4.5 min**. 2 judgment calls × (2,675 s + 300 s) =
**99.2 min** ("ninety nine"). Share **95.7%**, shown as 96%.

## F8 — The floor · C7, C8 (B09)

A ten-times faster assistant (1.5 s) saves **4.05 min** ("four minutes").
For any distance and any t_a ≥ 0, `W_aboard ≥ (1 - f) W_ground` — with f =
0.9, never below **a tenth**. C8 asserts it at six distances including R = 0
and R = 10⁶ s, at t_a = 0.

## F9 — CIMON (B04) · cited, see SOURCES.md

- Built by Airbus for the German space agency DLR, with IBM Watson; first
  session with Alexander Gerst on the ISS in **November 2018**.
- "CIMON does not process commands on board" — speech went by satellite
  link to the Columbus Control Centre in Germany, to the BIOTESC ground
  station in **Lucerne**, and over the internet to the **IBM Cloud in
  Frankfurt**, and back. Narration: "by satellite to the ground, through
  Switzerland, to a data centre in Frankfurt, and back."
- "the first one in space" — IBM described it as the first AI-powered
  astronaut assistant.

## F10 — Callisto (B07) · cited

A Lockheed Martin payload with Amazon's Alexa and Cisco Webex, flown aboard
Orion on the **uncrewed** Artemis I mission around the Moon (launched
November 2022). Its builders state the hardware and software allow **Alexa to
work without an internet connection**. The narration says exactly that and
claims nothing about how it performed.

## F11 — What the reel does NOT claim

No grade of either assistant's accuracy; no claim that Callisto's offline
design was motivated by light delay (the narration says only what it was
built to do); no claim that any real crew asks 20 questions a day.
