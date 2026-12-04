# FACTCHECK — How MIDI Works

Status: claims checked 2026-12-03 by an independent fact-check agent (Claude Code) against `week-14/_research/facts-midi.md`,
`midi.py`, `evidence/run.log` and `evidence/results.json` (plus three public help pages for B07, cited in place); 1 claim
(row 12) was held UNVERIFIED and has been re-voiced as proposed (now CORRECTED); Rohan V.'s review of the 4K finals
still to come.

Every spoken claim, plus the on-screen strings of B00, B07 and B08 (B01–B06 visuals not built at check time, so their
narration only), its source, and its verdict. "The run" means `midi.py` → `evidence/run.log` / `evidence/results.json` /
`evidence/scene.json` / `evidence/tune.mid` / `evidence/piano.wav` / `evidence/pluck.wav`. It is a **demonstration, not a
survey**: one original 8-bar tune in C major at 120 BPM (melody on channel 1, bass on 2, chord pad on 3, drums on 10),
written by `midi.py` as a format-1 Standard MIDI File byte by byte (480 ticks per quarter, running status on), read back
by its own parser (melody round trip identical) and rendered offline by its own maths-only instruments (no samples). The
cable timings are **arithmetic** from the spec's 31.25 kbit/s and 10 bits a byte, not a measurement of real hardware;
the "whole song on one cable" figure merges all tracks into one running-status stream for simplicity. The edit counts
come from rebuilding the file with one setting changed and comparing it byte for byte (same length). The renderer ignores
the program (instrument) number: B05's two sounds are chosen in code. No person is named (fellows-repo rule); people are
referred to by role. Confidence: HIGH / MED as graded in the fact sheet; "measured" = a number from the run. Verdicts:
PASS, PASS (simplified), EXEMPT (a title card or sign-off, not a claim); UNVERIFIED = held, blocks GATE F.

| # | Beat | Claim (as spoken / shown) | Source | Confidence | Verdict |
|---|---|---|---|---|---|
| 1 | B00 | Opening line "Hi, I am Row-Haan and this video is about how MIDI works …" | `docs/FELLOWS-SUBMISSION.md` line 29 ("Hi, I am [your name] and this video is about [summary of the topic].") | — | PASS (verbatim) |
| 2 | B00 | AI narration disclosed | on screen "Narration: AI voice (Kokoro af_bella), script by Rohan V." + `metadata.ai_disclosure` | — | PASS |
| 3 | B00 | How music gets sent as tiny messages instead of sound | §1 ("MIDI itself contains no sound"; Note On / Note Off are 3 bytes) | HIGH | PASS |
| 4 | B00 | I wrote my own file and player to see how | `midi.py`: `build()` writes `tune.mid`, `parse()` reads it back, `render()` turns the parsed notes into `piano.wav` / `pluck.wav`. "Player" = an offline renderer, not a live player | — | PASS (simplified) |
| 5 | B00 | Screen: "How does MIDI send music without sending any sound?" | a question; answered by §1 and rows 3, 9 | HIGH | PASS |
| 6 | B00 | Screen: "three bytes for every note" | §1 (a Note On is 3 bytes). Simplified: ending the note is a second message, and with running status a repeat Note On is 2 bytes (§2; the run's file uses running status, 1,348 vs 1,444 bytes). Read as "three bytes to start a note" | HIGH | PASS (simplified) |
| 7 | B00 | Screen: "a file is a list of timed messages" | §4 (SMF purpose: "time-stamped MIDI data"; every event has a delta time) | HIGH | PASS |
| 8 | B00 | Screen: "the instrument makes the sound" | §1 ("the receiving instrument makes the audio") | HIGH | PASS |
| 9 | B01 | MIDI doesn't carry sound. It carries instructions | §1 | HIGH | PASS |
| 10 | B01 | Press a key, and the keyboard sends three bytes: note on, which key, and how hard you hit it | §1 (status `1001nnnn` + key `0kkkkkkk` + velocity `0vvvvvvv`); run: first Note On "90 40 60" (Note On ch 1, note 64, velocity 96). Simplified: the status byte also carries the channel, and a keyboard using running status may skip it | HIGH | PASS (simplified) |
| 11 | B01 | "how hard you hit it" (velocity) | §1 Safe: "Velocity says how hard the key was hit". The narration never says velocity is volume (DON'T line respected). The run's "14.1 dB louder" line is about my instrument only and is not spoken; the B01 visual must not show velocity as a volume knob | HIGH | PASS |
| 12 | B01 | "… each from zero to one hundred and twenty-seven" → now "note on, then which key and how hard you hit it, both from zero to one hundred and twenty-seven" | §1: only **data** bytes are 7-bit (0–127); the status byte starts with a 1, and a Note On status is 0x90–0x9F (144–159). "Each" after a list of all three bytes includes "note on", which is wrong. Proposed: "Press a key, and the keyboard sends three bytes: note on, then which key and how hard you hit it, both from zero to one hundred and twenty-seven." (cues `on`, `which`, `hard`, `range` = "zero to one hundred" still resolve). Re-voiced as proposed. | HIGH | CORRECTED |
| 13 | B01 | Middle C is note sixty | §1 ("The MIDI specification only defines Middle C as note number 60"). No octave label spoken (DON'T respected) | HIGH | PASS |
| 14 | B01 | Let go, and it sends note off | §1 (Note Off = `1000nnnn` + key + velocity; the run's file writes 0x80 Note Offs). Simplified: many devices instead send a Note On with velocity 0, which the receiver treats as a note off (§1, MED). The B01 visual should show `80 …` and not claim it is the only way | HIGH / MED | PASS (simplified) |
| 15 | B02 | A MIDI file is a list of those messages, each with a wait before it | §4 (delta time = ticks since the last message; header sets ticks per quarter). Simplified: the file also holds a header, track chunks and non-note events (tempo, time signature, instrument changes); a "wait" can be zero | HIGH | PASS (simplified) |
| 16 | B02 | … like a player-piano roll | §4 Safe, verbatim: "A MIDI file is a list of timed note messages, like a player-piano roll." Not called a recording (DON'T respected) | HIGH | PASS |
| 17 | B02 | I wrote an eight-bar tune with melody, bass, chords and drums | run: "an original 8-bar tune in C major at 120 BPM: melody, bass, chords, drums"; `midi.py` `phrase`, `CHORDS` (C Am F G C Am G C), `BASS`, `PADS`, `DRUMS` | measured | PASS |
| 18 | B02 | The whole file is one thousand three hundred and forty-eight bytes | run: "file: 1348 bytes (format 1, 5 tracks, 480 ticks per quarter note), 313 channel messages, 155 notes" | measured | PASS |
| 19 | B02 | The same sixteen seconds … | run: "15.99 s at 120 BPM" (8 bars of 4/4 = 16 s; the last note-off is 10 ticks early) | measured | PASS |
| 20 | B02 | … as CD-quality audio is about two thousand times bigger | run: "the same 15.99 s as CD-quality audio (44.1 kHz, 16-bit, stereo WAV): 2,820,608 bytes, 2,092 times the MIDI file". "About two thousand" is honest rounding of 2,092. Uncompressed WAV, not MP3 (not claimed) | measured | PASS |
| 21 | B03 | The original cable sends thirty-one thousand two hundred and fifty bits a second | §2 (31.25 kbaud ±1%, 8-N-1, MIDI 1.0 Electrical Specification) | HIGH | PASS |
| 22 | B03 | One byte takes three hundred and twenty microseconds | §2 ("Each byte with its frame uses 320 microseconds"); run: "320 us per byte (10 bits at 31.25 kbit/s)" | HIGH | PASS |
| 23 | B03 | … so a note takes about a millisecond | §2 Safe ("one note takes about a millisecond to send"); run: "a Note On = 3 bytes = 960 us". "Takes" here means to send (cable context); not "instant" (DON'T respected) | HIGH | PASS |
| 24 | B03 | A four-note chord arrives one note at a time | §2 (one serial line, bytes in sequence); run: "a 4-note chord pressed at once arrives note by note" | HIGH | PASS |
| 25 | B03 | … the last one just under three milliseconds after the first | run `chord.arrive_us_full`: [960, 1920, 2880, 3840] µs, so with full 3-byte messages (the narration's own model, no running status assumed) the last note lands 3,840 − 960 = 2,880 µs after the first. Running status is not mentioned and not needed. With running status the gap is 1.92 ms, and the log's "2.88 ms" is measured from the press, not from the first note. The B03 visual must show full 3-byte messages, or label 2.88 ms "after the press" if it draws running status | measured | PASS |
| 26 | B04 | Because it's instructions, it's easy to change | §1, §4; rows 27–28 | HIGH | PASS |
| 27 | B04 | Speeding my tune up from 120 to 160 beats a minute changed three bytes of the file | run: "edit: tempo 120 -> 160 BPM changes 3 bytes of the file (song 15.99 s -> 11.99 s)"; §4 (tempo meta FF 51 03, µs per quarter: 500,000 = 07 A1 20 → 375,000 = 05 B8 D8, all three bytes differ) | measured | PASS |
| 28 | B04 | Swapping the melody's instrument changed just one | run: "a different melody instrument number changes 1 byte" (program 4 → 81 in the program-change message) | measured | PASS |
| 29 | B05 | Here's the same file, played by two instruments I made: a soft piano, then a bright pluck | `midi.py` `render(notes, lead)` from the parsed `tune.mid`; `voice()` "soft electric piano" and "bright pluck"; run: "rendered the same file twice with my own instruments: piano.wav and pluck.wav (17.19 s each)". Simplified: only the melody's instrument changes; bass, pad and drums are the same in both. At check time no `listen_clips` are in the beat sheet (B05 mix not run yet) | measured | PASS (simplified) |
| 30 | B06 | MIDI exists because rival makers agreed on one language | §3 Safe ("Rival companies agreed on a shared language"; Sequential Circuits and Roland co-led, other makers involved). No single company credited (DON'T respected) | HIGH | PASS |
| 31 | B06 | It was proposed in nineteen eighty-one | §3 Safe ("Proposed in 1981"; AES paper, October 1981). Not "invented in 1981" (DON'T respected); no city given | HIGH | PASS |
| 32 | B06 | In January 1983, a Sequential Circuits synth and a Roland synth played together in public | §3 (Winter NAMM, Anaheim, January 21–23, 1983: Prophet-600 and Jupiter-6; midi.org history chapter 6) | HIGH | PASS |
| 33 | B06 | Over forty years later, the same note messages still run keyboards and music apps | §6 Safe (the narration drops "every", which is more cautious); 1983 → 2026 = 43 years; §5 (MIDI 2.0 still carries MIDI 1.0 messages) | MED | PASS |
| 34 | B06 | … now over USB and Bluetooth | §6 ("USB has become the most widely used protocol for transporting MIDI data"; BLE-MIDI, 2015) | HIGH | PASS |
| 35 | B07 | To try it: open a free music-making app (was "free music app"; the optional wording below was taken) | advice. Fair in general: GarageBand (free, Apple) has a Piano Roll Editor for software-instrument regions (https://support.apple.com/guide/garageband/gbnd547cda7a/mac); BandLab offers 370+ free virtual instruments and a MIDI Editor on web, Android and iOS (https://help.bandlab.com/hc/en-us/articles/46380376077593-Using-BandLab-Virtual-Instruments). Not every "music app" edits notes (a streaming app does not); the lede and steps make the meaning clear. Optional, non-blocking: "a free music-making app" | — | PASS |
| 36 | B07 | … play or draw a few notes | GarageBand Piano Roll Editor (move, resize, re-pitch notes, set velocity), same Apple URL; BandLab MIDI Editor, same BandLab URL | — | PASS |
| 37 | B07 | … then change the instrument and watch the same notes sound new | GarageBand: choose a different patch for the track at any time (https://help.apple.com/garageband/mac/10.1.5/en.lproj/gbnd8417be34.html); BandLab: switch virtual instrument (BandLab URL above); same idea as rows 28–29 | — | PASS |
| 38 | B07 | Screen: title "Try MIDI Yourself", lede "Notes are messages you can edit.", steps "Open a free music-making app." / "Play or draw a few notes." / "Change the instrument.", spark "The notes stay; the sound is up to you." | summary of B01–B05 and rows 35–37 | — | PASS |
| 39 | B08 | "Note on, which key, and how hard." | summary of B01 (rows 10–11); names the three bytes without the range, so row 12's problem does not recur | HIGH | PASS |
| 40 | B08 | "I'm Row-Haan, for Humanitarians AI." | sign-off | — | EXEMPT (sign-off) |
| 41 | B08 | Screen: "How MIDI Works", "@HumanitariansAI", "Rohan V." | title card | — | EXEMPT (title card) |

## Held, with proposed wording (row 12 blocks GATE F)

- **Row 12 (B01).** Current: "Press a key, and the keyboard sends three bytes: note on, which key, and how hard you hit
  it, each from zero to one hundred and twenty-seven." The status byte ("note on") is never 0–127: status bytes run
  128–255, and Note On on channel 1 is 144 (0x90). Proposed: "Press a key, and the keyboard sends three bytes: note on,
  then which key and how hard you hit it, both from zero to one hundred and twenty-seven." Two words longer; every
  B01 cue (`on` "note on", `which` "which key", `hard` "how hard", `range` "zero to one hundred") still resolves.
  Change the verdict once the audio is regenerated, aligned and re-synced (`align.py` + `sync_cues.py`, then
  `props.durationSeconds`).

## Arithmetic, checked separately

- **The wire.** 31,250 bits/s ÷ 10 bits a byte = 3,125 bytes/s, so 1 ÷ 3,125 s = 320 µs a byte; a 3-byte Note On =
  960 µs. Chord, full messages: 960, 1,920, 2,880, 3,840 µs (last minus first = 2,880 µs). With running status
  (3 + 2 + 2 + 2 bytes): 960, 1,600, 2,240, 2,880 µs (last minus first = 1,920 µs; last minus press = 2,880 µs).
- **The file.** 1,348 bytes with running status, 1,444 without (run). Length: the last note-off is at
  32 quarters × 480 − 10 = 15,350 ticks; 15,350 ÷ 480 × 0.5 s = 15.99 s. At 160 BPM × 0.75 = 11.99 s.
- **The WAV.** round(15.9896 s × 44,100) = 705,141 frames × 4 bytes (16-bit stereo) + 44-byte header = 2,820,608
  bytes; ÷ 1,348 = 2,092.4.
- **Tempo bytes.** 60,000,000 ÷ 120 = 500,000 µs = 0x07A120; 60,000,000 ÷ 160 = 375,000 µs = 0x05B8D8: three
  bytes, all different, same file length.
- **Instrument byte.** Program-change data byte 0x04 → 0x51 (4 → 81; in General MIDI's 1–128 numbering, Electric
  Piano 1 → Lead 2 (sawtooth)). One byte.
- **First Note On.** 0x90 = 1001 0000: Note On, channel 1; 0x40 = 64 (E above middle C); 0x60 = 96.

## Not claimed

- That a real keyboard or cable was measured. All wire timings are arithmetic from the spec (§2); the "whole song"
  median 1.6 ms / worst 7.68 ms figures are not spoken.
- That velocity is volume (§1 DON'T). The run's "14.1 dB louder" describes my own piano and is not spoken.
- That a note can only be ended by a Note Off (row 14), or that a keyboard always sends the full status byte (rows 6, 10).
- That `midi.py`'s renderer reads the instrument number. B04 counts bytes; B05's two sounds are chosen in code, and
  only the melody changes between them.
- A city for the 1981 proposal, an exact Prophet-600 ship month, the SMF year, or a MIDI 2.0 date (§3–§5).
- That MIDI was "invented in 1981" or by one company (§3), or that MIDI 1.0 is "instant" (§2).
- That 1,348 bytes or "two thousand times" describe MIDI files in general. They are this one tune, against
  uncompressed CD-quality WAV (a compressed format would narrow the gap).
