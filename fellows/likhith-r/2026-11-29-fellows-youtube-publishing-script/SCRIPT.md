# SCRIPT — The Fellows YouTube Publishing Script

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this is my project update on the YouTube publishing script I built for the Fellows pipeline.

**B01 · BLUF** — Now a script uploads every passing video.

**B02 · HOOK** — Videos that pass the 4K check land as shortcuts in Pass, one folder per Fellow. Uploading was manual. Not anymore.

**B03 · WATCH** — Every ten minutes, it reads Drive's changes and logs new shortcuts as pending, skipping its own output and older files.

**B04 · SIZE** — Apps Script hands YouTube about fifty megabytes, so anything over forty-five is flagged too large. Nothing uploads.

**B05 · UPLOAD** — Otherwise, it uploads privately, titled from the file name, in Education, then adds it to the playlist.

**B06 · ONCE** — The video ID is saved first. When the playlist failed once, the retry skipped the upload.

**B07 · FAILURE** — Deleted files become gone. Five failures flag a person. Runs stop at four and a half minutes, locked against overlap.

**B08 · STATUS** — It was tested end to end on a test folder built like the real one. Next: the real Pass folder and playlist.

**B09 · CLOSE** — Uploads run themselves; people step in when the Sheet asks.

**B10 · YOUR_TURN** — Your turn. Ask Claude: which step in my work could a script run, and when should it ask me?

**B11 · OUTRO** — The Fellows YouTube publishing script. At Humanitarians AI.
