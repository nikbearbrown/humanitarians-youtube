# drive-qc — the HAI 4K check

A Google Apps Script that watches the shared folder of Fellow videos, checks every **new**
video for exact 4K at 16:9 or 9:16, and puts a **shortcut** to it in `Pass/<Fellow folder>`
or `Fail/<Fellow folder>`. Originals are never moved, copied or changed.

```
HAI Brutalist Videos/            ← the shared folder (ROOT_FOLDER_ID)
├── Brutalist_Vikhyat_R/         ← Fellow folders: where Fellows upload
│   └── reel.mp4                    the original stays here
├── Brutalist_Likhith/
├── …
├── Pass/                        ← result folders, created by setup() (or in RESULTS_FOLDER_ID; see below)
│   └── Brutalist_Vikhyat_R/     ← mirror folders, created the first time they are needed
│       └── reel.mp4  (shortcut)
└── Fail/
    └── Brutalist_Likhith/
        └── draft.mp4 (shortcut — the reason is in the log)
```

A video **passes** only at exactly **3840×2160** or **2160×3840**. Anything else fails, with
the reason recorded in the log sheet, e.g. `1920×1080 is 16:9 but not 4K`.

## How one run works

Every 10 minutes (by default):

1. **Collect.** The script asks Drive what changed since the last run and keeps only videos
   created after `setup()` and inside a Fellow folder. Each one becomes a `PENDING` row in the log sheet.
2. **Process.** For each `PENDING` row it reads the video size from Drive. If Drive has not
   finished processing the upload yet, the row stays `PENDING` and is checked again next run,
   for up to 24 h. Otherwise it makes the mirror folder if needed, creates the shortcut and
   records `PASS` or `FAIL`.

The log sheet is called "HAI 4K check — log" and sits in the running account's My Drive.

| Result | Meaning |
|---|---|
| `PASS` / `FAIL` | Checked; the shortcut is in Pass or Fail |
| `PENDING` | Waiting for Drive to read the video size |
| `UNASSIGNED` | Uploaded directly into the shared folder, not into a Fellow folder |
| `SKIPPED` | Inside a folder listed in `SKIP_FOLDERS` |
| `GONE` | Deleted before it could be checked |

## Files

| File | What it does |
|---|---|
| `appsscript.json` | Manifest: time zone, Drive API v3, permissions |
| `Rules.js` | The decisions: what passes, which Fellow a file belongs to (no Google calls) |
| `Config.js` | Reads the settings from Script properties |
| `Log.js` | The log sheet |
| `Folders.js` | Folder lookups; creates Pass/Fail, mirror folders and shortcuts |
| `Main.js` | `setup()`, `run()`, `teardown()` |
| `test/rules.test.js` | `node test/rules.test.js`: tests the rules |
| `test/sim.test.js` | `node test/sim.test.js`: runs the real script against a fake Drive |

## Set up (test first, then the HAI account)

### 1. Get the folder ID

Open the folder in Google Drive in your browser. The address looks like

```
https://drive.google.com/drive/folders/1AbCdEfGhIjKlMnOpQrStUvWxYz012345?usp=sharing
```

The ID is the part after `/folders/` and before `?`: here `1AbCdEfGhIjKlMnOpQrStUvWxYz012345`.
Sanjana's link works the same way. Paste it in a browser, then copy the ID from the address bar.

**For testing**, make your own folder first: in Drive, New → New folder → `HAI 4K test`.
Inside it, make `Brutalist_Vikhyat_R`, `Brutalist_Likhith` and `claude-nbb`. Share
`HAI 4K test` with Likhith as Editor, then copy its ID.

### 2. Create the script

1. Go to <https://script.google.com>, signed in to the account the script should run as
   (your own for testing). Click **New project** and rename it `HAI 4K check`.
2. **Project Settings** (gear) → tick **Show "appsscript.json" manifest file in editor**.
3. Back in **Editor**, open `appsscript.json` and replace its contents with this folder's `appsscript.json`.
4. Rename `Code.gs` to `Main`, then add the other files with **+ → Script**: `Rules`, `Config`,
   `Log`, `Folders`. Paste each `.js` file from this folder into the file with the same name.
   Do not paste anything from `test/`.
5. **Project Settings → Script properties → Add script property**:
   - `ROOT_FOLDER_ID`: the ID from step 1
   - `SKIP_FOLDERS` (optional): e.g. `claude-nbb, Claude_Bear, claude-musinique, filmloop`
   - `RESULTS_FOLDER_ID` (optional): a folder **outside** the shared folder for Pass and Fail.
     Share it only with the people who should see results. Without it, Pass and Fail sit
     inside the shared folder, where everyone with access to it can see them.
6. Save (Ctrl+S).

### 3. Run setup

In the editor, pick `setup` from the function list and click **Run**. Google asks for
permission: **Review permissions** → choose the account → **Advanced** →
**Go to HAI 4K check (unsafe)** → **Allow**. The warning appears because this is your own
unpublished script; it is expected.

The Execution log ends with `Watching "…" every 10 min. Log: <link>`. `Pass` and `Fail` now
exist in the folder, and the timer is on. Under **Triggers** (clock icon), edit the trigger
and set failure notifications to **Notify me immediately**.

### 4. Test

Four short test videos are in `brutalist-renders/drive-qc-test-videos/`:

| File | Size | Should be |
|---|---|---|
| `test-4k-16x9.mp4` | 3840×2160 | PASS |
| `test-4k-9x16.mp4` | 2160×3840 | PASS |
| `test-1080p-16x9.mp4` | 1920×1080 | FAIL (16:9 but not 4K) |
| `test-dci-4096x2160.mp4` | 4096×2160 | FAIL (not 16:9 or 9:16) |

Have **Likhith** upload them from his account into the Fellow folders, the way a Fellow
would. Also upload one directly into `HAI 4K test` (should be UNASSIGNED) and one into
`claude-nbb` (should be SKIPPED). Then wait for the timer or run `run` by hand, and check:
- the log rows,
- the shortcuts in `Pass/…` and `Fail/…`,
- that the originals have not moved,
- that a second `run` adds nothing new.

A real phone clip is worth one test too (see Limits).

**If Likhith's uploads never appear in the log**, the account's change list is not
reporting files other people add to a folder shared with it. Add the script property
`COLLECT` = `query` and run again. That switches to searching for videos created since the
last run, and nothing else changes.

### 5. Move to the YouTube HAI account

1. In the test project, run `teardown` to stop its timer.
2. Repeat steps 2–3 signed in to the YouTube HAI Gmail, with `ROOT_FOLDER_ID` set to
   HAI Brutalist Videos. That account needs **Editor** access on the folder; `setup()`
   checks this and stops with a clear message if it is missing.

`setup()` starts from "now": videos already in the folder are never checked. Running it
again restarts from that moment.

## Limits — say these in the demo

- **Only the size is checked.** Drive's metadata cannot tell true 4K from 1080p upscaled to
  3840×2160, or a letterboxed or cropped picture inside a 4K frame. Telling those apart needs
  frame analysis, which Apps Script cannot do.
- **Phone recordings** may report their size before rotation. Test one real phone clip.
- **A video moved in from outside** the folder (not uploaded) keeps its original creation
  date. If that date is before `setup()`, the script treats it as old and skips it.
- **Without `RESULTS_FOLDER_ID`, everyone with access to the shared folder can see Pass and Fail**,
  including other Fellows' results. Set it to keep results private. People opening a shortcut
  still need access to the original video.
- **A replaced file is not re-checked.** Uploading a new version of a file that keeps its ID
  is not rechecked in this version.
