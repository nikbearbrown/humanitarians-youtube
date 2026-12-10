import json, os, subprocess, sys, wave
sys.path.insert(0, os.path.dirname(__file__))
from content import VIDEOS

ROOT = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(ROOT, "audio")
os.makedirs(AUD, exist_ok=True)

PS = r'''
param([string]$Job)
Add-Type -AssemblyName System.Speech
$items = Get-Content -Raw -Encoding UTF8 $Job | ConvertFrom-Json
foreach ($it in $items) {
  $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
  $s.SelectVoice($it.voice)
  $s.Rate = 1
  $fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(24000, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
  $s.SetOutputToWaveFile($it.file, $fmt)
  $s.Speak($it.text)
  $s.Dispose()
}
'''
open(os.path.join(ROOT, "tts.ps1"), "w", encoding="utf-8").write(PS)

jobs = []
for key, v in VIDEOS.items():
    for i, sc in enumerate(v["scenes"]):
        jobs.append(dict(voice=v["voice"], text=sc["narr"], file=os.path.join(AUD, f"{key}_{i:02d}.wav")))
jp = os.path.join(ROOT, "tts_job.json")
json.dump(jobs, open(jp, "w", encoding="utf-8"))
subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", os.path.join(ROOT, "tts.ps1"), jp], check=True)

durs = {}
for key, v in VIDEOS.items():
    total = 0; words = 0
    for i, sc in enumerate(v["scenes"]):
        with wave.open(os.path.join(AUD, f"{key}_{i:02d}.wav")) as w:
            d = w.getnframes() / w.getframerate()
        durs[f"{key}_{i:02d}"] = d
        total += d; words += len(sc["narr"].split())
    print(key, "words", words, "narration sec", round(total, 1))
json.dump(durs, open(os.path.join(ROOT, "durations.json"), "w"))
