"""Local, inspectable media measurements; no hosted transcription or model fetch."""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import math
import os
import re
import subprocess
import time

RUNTIME = Path(__file__).resolve().parent


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def command(args):
    result = subprocess.run([str(x) for x in args], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError("Media command failed; returncode " + str(result.returncode))
    return result


def pcm_digest(path):
    process = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path),
                                "-vn", "-ac", "2", "-ar", "48000", "-f", "s16le", "-"],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    digest = hashlib.sha256()
    count = 0
    for chunk in iter(lambda: process.stdout.read(1024 * 1024), b""):
        digest.update(chunk)
        count += len(chunk)
    errors = process.stderr.read()
    if process.wait() or errors:
        raise RuntimeError("PCM decode failed")
    return {"sha256": digest.hexdigest(), "bytes": count,
            "format": "signed little-endian 16-bit PCM; stereo; 48000 Hz"}


def validate_video_timeline(sheet, video):
    # The canonical compiler pads each measured beat to the next frame.
    expected_frames = sum(math.ceil(float(beat["actual_duration_s"]) * 24 - 1e-8)
                          for beat in sheet["beats"])
    actual_frames = int(video["nb_frames"])
    video_duration = float(video["duration"])
    expected_duration = expected_frames / 24
    if actual_frames != expected_frames:
        raise RuntimeError("Video frame count differs from the complete measured beat timeline")
    if abs(video_duration - expected_duration) > 1 / 48:
        raise RuntimeError("Video duration differs from the complete measured beat timeline")
    return {"expected_frames": expected_frames, "actual_frames": actual_frames,
            "expected_video_duration_s": expected_duration,
            "actual_video_duration_s": video_duration,
            "duration_tolerance_s": 1 / 48, "status": "pass"}


def transcript_mismatches(expected, observed):
    # Ignore capitalization only. Decimal points, signs, names and all punctuation
    # stay visible in the raw mismatch ledger, including orthographic differences.
    left = [word.casefold() for word in expected]
    right = [word["word"].casefold() for word in observed]
    mismatches = []
    for tag, a, b, c, d in difflib.SequenceMatcher(None, left, right, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        mismatches.append({"type": tag, "expected": " ".join(expected[a:b]),
                           "recognized": " ".join(word["word"] for word in observed[c:d]),
                           "start_s": observed[c]["start_s"] if c < len(observed) else None,
                           "end_s": observed[d-1]["end_s"] if d > c else None,
                           "disposition": "pending review; no mismatch suppressed"})
    return mismatches


def measurements(aspect):
    start = time.perf_counter()
    folder = RUNTIME / aspect
    source = folder / "exports/RLEnvironment_PoojithK.mp4"
    output = folder / "qa"
    output.mkdir(exist_ok=True)
    if (output / "measurements.json").exists():
        raise RuntimeError("Refusing to overwrite finished QA measurements")
    probe = json.loads(command(["ffprobe", "-v", "error", "-show_format",
                               "-show_streams", "-of", "json", source]).stdout)
    video = next(s for s in probe["streams"] if s["codec_type"] == "video")
    audio = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    expected = (2160, 3840) if aspect == "portrait" else (3840, 2160)
    if (video["width"], video["height"]) != expected or video["r_frame_rate"] != "24/1":
        raise RuntimeError("Export is not the requested native 4K at 24 fps")
    sheet = json.loads((folder / "beat_sheet.json").read_text())
    timeline = validate_video_timeline(sheet, video)
    loudness = command(["ffmpeg", "-hide_banner", "-i", source, "-vn", "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    block = re.findall(r"\{[^{}]*\}", loudness.stderr, flags=re.S)[-1]
    loud = json.loads(block)
    silence = command(["ffmpeg", "-hide_banner", "-i", source, "-vn", "-af",
                       "silencedetect=noise=-35dB:d=0.1", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", silence.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", silence.stderr)]
    duration = float(probe["format"]["duration"])
    if len(starts) > len(ends):
        ends.append(duration)
    intervals = [{"start_s": a, "end_s": b, "duration_s": round(b-a, 6)}
                 for a, b in zip(starts, ends)]
    longest = max(intervals, key=lambda x: x["duration_s"]) if intervals else None
    frames = output / "two-fps"
    frames.mkdir(exist_ok=False)
    # Complete decode and a real two-frame-per-second sampling of the actual export.
    command(["ffmpeg", "-v", "error", "-i", source, "-vf", "fps=2",
             frames / "frame-%04d.png"])
    stills = []
    for name, seconds in [("results", 42), ("certificates", 55), ("replay", 68)]:
        destination = output / (name + ".png")
        command(["ffmpeg", "-v", "error", "-ss", str(seconds), "-i", source,
                 "-frames:v", "1", destination])
        stills.append({"file": destination.name, "at_s": seconds,
                       "sha256": hashlib.sha256(destination.read_bytes()).hexdigest()})
    beat_frames = []
    elapsed = 0.0
    for beat in sheet["beats"]:
        seconds = float(beat["actual_duration_s"])
        for fraction in [.15, .5, .85]:
            destination = output / f"{beat['beat_id']}-{round(fraction*100):02d}.png"
            command(["ffmpeg", "-v", "error", "-ss", str(elapsed + seconds*fraction),
                     "-i", source, "-frames:v", "1", destination])
            beat_frames.append({"file": destination.name, "beat": beat["beat_id"],
                                "fraction": fraction, "at_s": elapsed+seconds*fraction})
        elapsed += seconds
    receipt = {"aspect": aspect, "file": "RLEnvironment_PoojithK.mp4",
               "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
               "bytes": source.stat().st_size, "duration_s": duration,
               "width": video["width"], "height": video["height"],
               "fps": video["r_frame_rate"], "audio_codec": audio["codec_name"],
               "complete_video_timeline": timeline,
               "audio_channels": audio["channels"], "sample_rate": int(audio["sample_rate"]),
               "integrated_lufs": float(loud["input_i"]),
               "true_peak_dbtp": float(loud["input_tp"]),
               "loudness_range_lu": float(loud["input_lra"]),
               "loudness_method": "ffmpeg loudnorm analysis; input measurements; no audio modification",
               "silence_method": "ffmpeg silencedetect; below -35 dB for at least 0.1 s",
               "longest_silence": longest, "silences": intervals,
               "decoded_audio_pcm": pcm_digest(source), "stills": stills,
               "two_fps_sample_count": len(list(frames.glob("frame-*.png"))),
               "beat_samples": beat_frames, "elapsed_s": round(time.perf_counter()-start, 3),
               "human_visual_review": "pending", "independent_whisper": "pending"}
    write_json(output / "measurements.json", receipt)
    print(json.dumps({k: v for k, v in receipt.items() if k not in ["silences", "beat_samples"]}), flush=True)


def contact_sheets(aspect):
    from PIL import Image, ImageDraw, ImageFont
    output = RUNTIME / aspect / "qa"
    font = ImageFont.truetype("DejaVuSans.ttf", 18)
    for group, paths in [("timeline", sorted((output / "two-fps").glob("frame-*.png"))),
                         ("beats", sorted(output.glob("B*.png")))]:
        tile_w, tile_h = (240, 450) if aspect == "portrait" else (400, 250)
        columns = 6 if aspect == "portrait" else 4
        page_size = columns * 4
        for page, offset in enumerate(range(0, len(paths), page_size), 1):
            selection = paths[offset:offset+page_size]
            canvas = Image.new("RGB", (columns*tile_w, 4*tile_h), "#F3EBDD")
            draw = ImageDraw.Draw(canvas)
            for i, path in enumerate(selection):
                image = Image.open(path).convert("RGB")
                image.thumbnail((tile_w, tile_h-28))
                x, y = (i % columns)*tile_w, (i // columns)*tile_h
                canvas.paste(image, (x+(tile_w-image.width)//2, y))
                draw.text((x+5, y+tile_h-25), path.stem, font=font, fill="black")
            canvas.save(output / f"contact-{group}-{page:02d}.jpg", quality=92)
    print("Contact sheets created from actual export frames", flush=True)


def transcribe(model_path, aspect):
    """Raw mismatch ledger: never hide numeric or name differences with normalization."""
    from faster_whisper import WhisperModel
    folder = RUNTIME / aspect
    source = folder / "exports/RLEnvironment_PoojithK.mp4"
    output = folder / "qa"
    if (output / "whisper.json").exists():
        raise RuntimeError("Refusing to overwrite the independent transcript")
    start = time.perf_counter()
    model = WhisperModel(str(model_path), device="cpu", compute_type="int8",
                         local_files_only=True, cpu_threads=4)
    segments, _ = model.transcribe(str(source), language="en", beam_size=5,
                                   word_timestamps=True, condition_on_previous_text=False)
    observed = [{"word": word.word.strip(), "start_s": float(word.start),
                 "end_s": float(word.end)} for segment in segments
                for word in (segment.words or [])]
    sheet = json.loads((folder / "beat_sheet.json").read_text())
    expected = " ".join(b.get("narration_text", "") for b in sheet["beats"]).split()
    mismatches = transcript_mismatches(expected, observed)
    record = {"method": "faster-whisper CPU int8; English; beam5; no initial prompt; condition_on_previous_text=false",
              "source_pcm": pcm_digest(source), "words": observed,
              "comparison": "Casefold only; numeric signs, decimal points and all punctuation retained",
              "mismatches": mismatches, "expected_word_count": len(expected),
              "recognized_word_count": len(observed), "elapsed_s": round(time.perf_counter()-start, 3)}
    write_json(output / "whisper.json", record)
    print(json.dumps({"mismatch_count": len(mismatches), "elapsed_s": record["elapsed_s"]}), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["measure", "contacts", "whisper"])
    parser.add_argument("--aspect", choices=["landscape", "portrait"], required=True)
    parser.add_argument("--model", type=Path)
    args = parser.parse_args()
    os.environ.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                       "PYTHONDONTWRITEBYTECODE": "1"})
    if args.phase == "measure":
        measurements(args.aspect)
    elif args.phase == "contacts":
        contact_sheets(args.aspect)
    else:
        if not args.model:
            parser.error("An existing checked local Whisper model is required")
        transcribe(args.model, args.aspect)


if __name__ == "__main__":
    main()
