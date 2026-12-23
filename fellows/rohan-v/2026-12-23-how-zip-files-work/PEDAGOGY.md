# PEDAGOGY — "How ZIP Files Work"

How the reel teaches someone who has used ZIP files and never looked inside one.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one short song carried through the first four beats, so
the repeats are visible and countable; "LZ77", "Huffman" and "DEFLATE" are never said; every number is measured.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | how can a file get smaller without losing anything? | expect to see inside one |
| B01 REPEATS | a song with one chorus three times | spot what is wasted |
| B02 COPY | "go back 434, copy 235" in three bytes | explain the first step |
| B03 SHORT CODES | e takes 4 bits, J takes 9 | explain the second step |
| B04 NOTHING LOST | 1,228 bytes to 537, and back, byte for byte | say why it is safe |
| B05 WHAT SHRINKS | 87%, 77%, 8%, 1%, 1% | predict which files are worth zipping |
| B06 THE LIMIT | random data grows; 8 files, 7 shorter ones | explain why zipping a zip is pointless |
| B07 WHAT TO DO | zip text, skip media, zip folders to send | choose |
| B08 OUTRO | copy the repeats, shorten the codes, lose nothing | — |

## Choices worth defending

- **A song as the example.** Its chorus is the clearest repeat most people know, and it suits a music project.
- **A ZIP maker written for the film.** A library would give the sizes but not the insides: the 434, the 235, the 24
  bits and each letter's code length come from my own encoder, and other programs open its files.
- **Three outside programs check it.** If my encoder were wrong, "nothing is lost" would be worthless.
- **The limit is shown with files of three bits,** so it can be counted: eight files, seven shorter places.
