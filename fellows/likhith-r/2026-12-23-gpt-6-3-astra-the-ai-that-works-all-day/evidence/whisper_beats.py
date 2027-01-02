"""whisper_beats.py — transcribe each beat mp3 (faster_whisper base.en) to check Kokoro read the script."""
import pathlib, sys
from faster_whisper import WhisperModel
reel = pathlib.Path(sys.argv[1]); size = sys.argv[2] if len(sys.argv) > 2 else "base.en"
m = WhisperModel(size, compute_type="int8")
for p in sorted((reel / "mp3").glob("beat-B*.mp3")):
    segs, _ = m.transcribe(str(p), beam_size=5, initial_prompt="GPT-6.3 Astra, OpenAI, Codex, API, Persistent mode, Likhith, Claude")
    print(p.stem, "|", " ".join(s.text.strip() for s in segs))
