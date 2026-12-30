# FACTCHECK — How ZIP Files Work

Status: checked claim by claim by Claude, 2026-12-23, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **MEASURED**: `zipfiles.py` → `evidence/run.log` and `evidence/measurements.json`. A ZIP maker written from the DEFLATE
  specification (not a library call), run on seven files. Every zip was then opened by three programs that are not
  mine (Python's `zipfile`, `unzip`, Windows `tar`) and compared byte for byte.
- **SOURCED**: RFC 1951, "DEFLATE Compressed Data Format Specification", <https://www.rfc-editor.org/rfc/rfc1951>
  (copy in `week-17/_research/rfc1951.txt`), and the two sources in [SOURCES.md](./SOURCES.md).

Verdicts: PASS, with a note in brackets where it is an inference, a simplification or only partly tested.

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B01 | A song written for this test: twelve hundred characters, the chorus three times, word for word | 1,228; 3 × 233 characters | MEASURED `evidence/song.txt` (chorus at 210, 644, 995) | PASS |
| B01 | Saved as plain text, every letter takes the same space | 1 byte each, 1,228 bytes | MEASURED (the song is plain ASCII) | PASS |
| B02 | ZIP looks back and leaves a note: go back this far, copy this much | mechanism | SOURCED: RFC 1951 §2: "pointers to duplicated strings, where a pointer is represented as a pair <length, backward distance>" | PASS |
| B02 | Go back 434 characters, copy 235 | 434, 235 | MEASURED (the copy at character 643). It is 235, not 233, because the line breaks round the chorus match too | PASS |
| B02 | That note takes three bytes | 24 bits | MEASURED | PASS |
| B03 | Plain text spends eight bits on every letter | 8 | definition (one byte) | PASS |
| B03 | Common letters get short codes, rare ones longer | mechanism | SOURCED: RFC 1951 §3.2.1–3.2.2 (Huffman coding) | PASS |
| B03 | In my song, a small e takes four bits and a capital J nine; k takes eight | 4, 9, 8 | MEASURED (code lengths in the zip) | PASS |
| B04 | 1,228 bytes to 537: less than half | 43.7% of the size | MEASURED | PASS |
| B04 | Three other programs opened it; every byte came back the same | identical | MEASURED: Python `zipfile`, `unzip`, Windows `tar` | PASS |
| B05 | A plain table of practice times shrank 87%; my notes 77%; raw sound 8% | 86.7%, 76.6%, 7.5% | MEASURED (practice-log.csv, readmes.txt, tune.wav) | PASS |
| B05 | An MP3 or a JPEG, about one percent | 0.9%, 1.1% | MEASURED (tune.mp3, picture.jpg) | PASS |
| B05 | Because they've already been squeezed | mechanism | SOURCED: both formats end in Huffman coding themselves (ITU-T T.81 for JPEG; the MPEG-1 audio notes for MP3) | PASS (search excerpts) |
| B06 | Pure random data came out slightly bigger | 500,000 → 500,243 (+243 bytes) | MEASURED; RFC 1951 §1.5 expects a small growth ("5 bytes per 32K-byte block" at worst, plus the zip's own headers) | PASS |
| B06 | No lossless method can shrink everything | counting argument | SOURCED: RFC 1951 §1.5: "no lossless compression algorithm can compress every possible input data set" | PASS |
| B06 | Eight files are three bits long, only seven are shorter | 2³ = 8; 1 + 2 + 4 = 7 | arithmetic (the 1 is the empty file) | PASS |
| B07 | Zip text, tables and logs; don't bother with music, photos or video to save space; zip a folder to send it as one file | advice | follows from B05; video was not tested (see limits) | PASS (video untested) |

## Honest limits (said or shown where they matter)

- **The files were made for this film.** The practice table is made up and very regular, so 87% is a good case. The
  tune is synthesised and the picture is computer-made; a real recording or photo will differ by a few percent. The
  notes are real: my own past README files joined together.
- **The song was written for the test, with a chorus sung three times.** Text with fewer repeats shrinks less.
  RFC 1951 says English text "usually compresses by a factor of 2.5 to 3" on larger files.
- **"My notes" are README files,** which repeat headings and links, so they shrink well.
- **Video was not tested.** The advice includes it because common video formats are compressed too.
- **One method.** ZIP can hold other methods; this is DEFLATE, the usual one. My encoder comes within about 4% of a
  standard library's best setting on every file, and matches it exactly on the song.
- **"Nothing is lost" is about ZIP.** MP3 and JPEG do throw detail away when they are made; ZIP doesn't.
