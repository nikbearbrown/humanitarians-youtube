# FACTCHECK — THE MODULUS

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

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

