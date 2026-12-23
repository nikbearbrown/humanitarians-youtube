# SOURCES — How ZIP Files Work

Pages read 2026-12-23. No person is named here, in the narration or on screen (fellows-repo rule).

## The method

- RFC 1951, "DEFLATE Compressed Data Format Specification version 1.3" (1996). The look-back copies (up to 32K back, 3 to
  258 bytes long), the Huffman codes, stored blocks, and the counting argument that no lossless method shrinks
  everything. `zipfiles.py` is written from it. <https://www.rfc-editor.org/rfc/rfc1951>

## Why MP3 and JPEG barely shrink (search excerpts only; the documents were not read in full)

- ITU-T T.81, the JPEG standard: the baseline process uses Huffman coding.
  <https://www.w3.org/Graphics/JPEG/itu-t81.pdf>
- MPEG-1 Audio, the standards group's own notes: the quantized values are Huffman coded.
  <https://mpeg.chiariglione.org/node/48>

## The test files

All made here; nothing was downloaded: a song written for this test, my own past README files, a made-up practice log, a
synthesised tune (WAV, and MP3 through ffmpeg), a computer-made picture (JPEG) and random bytes.
