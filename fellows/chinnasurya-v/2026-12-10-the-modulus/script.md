# THE MODULUS
### A public key is not a file, it is two numbers

Single-topic explainer. Source: `medhavi-hub/lib/lti-utils.ts`,
`app/api/lti/jwks/route.ts`, and the JSON Web Key specification.

---

## ART DIRECTION

**Script-native brutalism.** Same system as the other reels in this series.

| Role | Value |
|---|---|
| ground | `#0A0A0A` |
| paper | `#F2F0EB` |
| signal | `#E8452C` |
| mute | `#6B6B6B` |

Four colours. Never a fifth.

**Type** — two families only. Display: one grotesk, weight 700+, tracking -2%.
Data/labels: one mono, 400/700.

**Layout** — single column, stacked. Every beat must read at 16:9 and at 9:16
without a second layout.

**Hard rules**

- Hard cuts only. No easing, no fades between states.
- `border-radius: 0`. Boxes drawn as four filled rectangles.
- No screenshots, no logos, no photography. Drawn frames only.
- Field names appear in mono, exactly as the specification names them.
- **No key material of any kind appears, real or invented.** Values are drawn as
  solid blocks, never as characters.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. Our key was correct, our endpoint served it, and the other
> side could not use it. This video is about what a public key actually is.

**Shot** — TITLE. "THE MODULUS" flush left; signal rule above; mono subtitle
`WHAT A JWK ACTUALLY CONTAINS`.

---

### B01 — THE SYMPTOM

> We publish our public key so the other side can verify anything we sign. The
> endpoint returned a perfectly valid document. The other side rejected it. No
> error worth reading, just a key it would not accept.

**Shot** — Two rows: `VALID RESPONSE` in mute. Hard cut.
`UNUSABLE KEY` in signal.

---

### B02 — HOW WE USUALLY MEET KEYS

> You generate a key and you get a file. It has a header line, a block of
> base64, a footer line. You copy it around, you paste it into configuration,
> and you start to think of that blob as being the key. It is not. It is a
> container.

**Shot** — Three stacked blocks: a thin mute bar, a tall mute block, a thin
mute bar. Hard cut. One signal row beneath: `A CONTAINER, NOT THE KEY`.

---

### B03 — WHAT THE KEY ACTUALLY IS

> An RSA public key is two numbers. A very large one called the modulus, and a
> small one called the exponent. That is the entire key. The file wraps those
> two numbers in a structure that also records what kind of key it is and what
> it is for.

**Shot** — Two mono rows in paper: `MODULUS - VERY LARGE` and
`EXPONENT - SMALL`. Hard cut to one signal row: `THAT IS THE WHOLE KEY`.

---

### B04 — WHAT THE OTHER SIDE EXPECTED

> The format we publish in does not want the container. It asks for the numbers
> directly, each in its own named field. `n` for the modulus, `e` for the
> exponent, plus the key type, the algorithm and an identifier. What we were
> putting in the field named `n` was the whole encoded container.

**Shot** — Five mono field names in mute: `kty`, `n`, `e`, `alg`, `kid`. The
`n` row hard cuts to signal, and a solid block appears beside it, oversized.

---

### B05 — WHY NOTHING COMPLAINED

> This is the part worth keeping. Our output was valid JSON. Every required
> field was present. Every value was a legal base64 string. Nothing we could run
> on our own side had any reason to object. It was only wrong in the one place
> we could not see, which was the other party's parser.

**Shot** — Three mute rows: `VALID JSON`, `ALL FIELDS PRESENT`,
`LEGAL ENCODING`. Hard cut to one signal row: `AND STILL WRONG`.

---

### B06 — HOW IT WAS FOUND

> Not by reading our code, which looked fine, and not from an error message,
> because there was not a useful one. By taking the specification and checking
> our output against it field by field, asking for each one what is this
> supposed to contain, rather than is this present.

**Shot** — Two rows: `IS IT PRESENT` in mute. Hard cut.
`WHAT IS IT SUPPOSED TO BE` in signal.

---

### B07 — OUTRO

> When you publish something another party will parse, valid is not the same as
> correct. Your tests check that you produced output. Only the specification
> tells you whether it means what you intended. If an integration fails on a
> structure that looks right, go and read the field definitions.

**Shot** — Two rows: `VALID` in mute, `IS NOT CORRECT` in signal. Hard cut to
the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B03 | An RSA public key consists of a modulus and a public exponent | RFC 8017, section 3.1 |
| 2 | B04 | A JWK represents an RSA public key with `n` and `e` as base64url-encoded values, alongside `kty`, `alg` and `kid` | RFC 7517 and RFC 7518, section 6.3 |
| 3 | B04 | The endpoint was placing the full encoded key structure in the `n` field | `lib/lti-utils.ts`, corrected to emit the modulus |
| 4 | B05 | The malformed response was still structurally valid JSON with all required members present | Property of the defect; nothing local validated the semantics of the field |

**Scope, stated precisely.** This is an interoperability defect, not a security
one. No private key was ever exposed, and the public key is public by design.
The consequence was that the other party could not verify our signatures, so the
integration did not work at all, which is a loud failure rather than a silent
one.

**Invented values: none, and no key material is drawn.** Every key value in
every frame is a solid block, never characters, so no frame can be mistaken for
a real or sample key.
