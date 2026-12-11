# Weekly Report — Week of December 7, 2026

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 21 · [weekly-hours/2026-12-07-weekly-hours.md](../../weekly-hours/2026-12-07-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (17 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *RSA: The Math Behind the Padlock* and *Merkle Trees: One Hash to Check Them All*.
2. **Testing the Part 2 pipeline (YouTube publishing script): found that uploaded videos cannot be added to other playlists; fix not done yet** (4 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| RSA: The Math Behind the Padlock | 9 | [16:9](https://drive.google.com/file/d/1j6YlgcNEqkYpIZeV8nbIoC-xvH8PfSma/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1EkGrvAI6ive3NpEWeZgXbuEC1rWccSe7/view?usp=sharing) | [2026-12-09-rsa-the-math-behind-the-padlock/](../../2026-12-09-rsa-the-math-behind-the-padlock/) | [Fact-check](../../2026-12-09-rsa-the-math-behind-the-padlock/FACTCHECK.md) (signed off) · [Sources](../../2026-12-09-rsa-the-math-behind-the-padlock/SOURCES.md) · [Evidence](../../2026-12-09-rsa-the-math-behind-the-padlock/evidence/) · [Script](../../2026-12-09-rsa-the-math-behind-the-padlock/SCRIPT.md) · [Build log](../../2026-12-09-rsa-the-math-behind-the-padlock/BUILD-LOG.md) · [Frictional log](../../2026-12-09-rsa-the-math-behind-the-padlock/FRICTIONAL.md) |
| Merkle Trees: One Hash to Check Them All | 8 | [16:9](https://drive.google.com/file/d/1KsGJDE4lCqjMOTVCCjBYIUE4M8MjPzJB/view?usp=sharing) · [9:16](https://drive.google.com/file/d/15DHKhDLZW3snwG4cYpgPNCP-AbDjNpiR/view?usp=sharing) | [2026-12-10-merkle-trees-one-hash-to-check-them-all/](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/) | [Fact-check](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/FACTCHECK.md) (signed off) · [Sources](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/SOURCES.md) · [Evidence](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/evidence/) · [Script](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/SCRIPT.md) · [Build log](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/BUILD-LOG.md) · [Frictional log](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/FRICTIONAL.md) |

- **RSA: The Math Behind the Padlock.** A 60-second explainer on RSA: how a public padlock and a private key let two strangers share a secret over an open network, why the secret is safe while factoring stays hard, what RSA really does behind the browser padlock, and why NIST plans to retire it. Sources: Rivest, Shamir & Adleman (1978), Diffie & Hellman (1976), RFC 8017 (PKCS #1), RFC 8446 (TLS 1.3), the RSA-250 factoring announcement (2020), Shor (1994), NIST's FIPS 203/204/205 (2024) and NIST IR 8547.
- **Merkle Trees: One Hash to Check Them All.** A 60-second explainer on Merkle trees: how hashing hashes in pairs gives one root fingerprint for a whole dataset, how one changed byte is found by walking down the tree, why proving one item is included takes only about twenty hashes for a million items, and where Git, Bitcoin and certificate logs use it. Sources: Merkle (CRYPTO '87) and US Patent 4,309,569, Nakamoto (2008), RFC 6962 (Certificate Transparency), FIPS 180-4 (SHA-256), Stevens et al. (SHAttered, 2017) and Git's documentation.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| Testing the Part 2 pipeline (YouTube publishing script): found that uploaded videos cannot be added to other playlists; fix not done yet | 4 | [Part 2 Apps Script code](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/) · [Project update](../../2026-11-29-fellows-youtube-publishing-script/README.md) · [Pipeline overview (Vikhyat R.)](../../../vikhyat-r/2026-12-07-drive-to-youtube-pipeline/README.md) |

| Issue found in testing | Status |
|---|---|
| Videos uploaded by the Part 2 script cannot be added to other playlists | found this week; fix not done yet |

### Pipeline evidence: Part 2 (YouTube publishing script)

Part 2 takes every video that passed the 4K check (Part 1) and publishes it to the HAI YouTube channel as Private, without double uploads.

| Item | Link |
|---|---|
| Part 2 Apps Script code (mine) | [Main.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Main.js) · [Rules.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Rules.js) · [Config.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Config.js) · [Folders.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Folders.js) · [Log.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Log.js) · [Debug.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Debug.js) · [appsscript.json](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/appsscript.json) · [READ-ME-FIRST.txt](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/READ-ME-FIRST.txt) |
| Runs of the code | [size rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/rules_run.out.txt) · [title rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/title_run.out.txt) · [full state-flow simulation](../../2026-11-29-fellows-youtube-publishing-script/evidence/sim.out.txt) · [all evidence](../../2026-11-29-fellows-youtube-publishing-script/evidence/) |
| Project update video | [Work report](../../2026-11-29-fellows-youtube-publishing-script/README.md) · [16:9](https://drive.google.com/file/d/1haiIA8Fwr1LvZzsOaxcXfbMfKTV9CldT/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1DxyU6gzyHL5j4kxNAVYCoACazWtVR75D/view?usp=sharing) |
| Pipeline overview and credits (Vikhyat R.; credits Part 2 to Likhith R. and Vikhyat R.) | [drive-to-youtube-pipeline/README.md](../../../vikhyat-r/2026-12-07-drive-to-youtube-pipeline/README.md) |

## Records

- Hours: [weekly-hours/2026-12-07-weekly-hours.md](../../weekly-hours/2026-12-07-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [RSA: The Math Behind the Padlock](../../2026-12-09-rsa-the-math-behind-the-padlock/FRICTIONAL.md) · [Merkle Trees: One Hash to Check Them All](../../2026-12-10-merkle-trees-one-hash-to-check-them-all/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
