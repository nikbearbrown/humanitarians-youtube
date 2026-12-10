"""Episode-local orchestration. Installed toolkit and shared indexes stay unchanged."""
from pathlib import Path
from fractions import Fraction
import argparse
import difflib
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time

TOOLKIT = Path.home() / "brutalist.art"
RUNTIME = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def safe(text):
    text = str(text)
    known_roots = {str(Path.home()), str(TOOLKIT), str(RUNTIME)}
    for value in sorted(known_roots, key=len, reverse=True):
        text = text.replace(value, "<runtime>")
    # Redact generic filesystem paths without encoding a machine-specific prefix.
    return re.sub(r"(?<![:/\w])(?:[A-Za-z]:[\\/]|/)(?:[^/\\\s]+[/\\]){2,}[^/\\\s]*",
                  "<runtime>", text)


def write_json(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sync_portrait_plan(sheet):
    plan = sheet["metadata"]["planned_portrait"]
    for beat in sheet["beats"]:
        if "remotion" not in beat.get("shot", {}):
            continue
        rem = json.loads(json.dumps(beat["shot"]["remotion"]))
        if not rem["pattern"].endswith("916"):
            rem["pattern"] += "916"
        if beat["beat_id"] == "B99CREDIT":
            rem["props"]["lines"] = ["Poojith K.", "Humanitarians AI", "@HumanitariansAI"]
        plan["beat_overrides"][beat["beat_id"]] = rem



def apply_portrait_plan(sheet):
    """Materialize the recorded native portrait visuals and per-beat QC."""
    plan = sheet["metadata"].get("planned_portrait", {})
    if "channel_title" in plan:
        sheet["metadata"]["channel_title"] = plan["channel_title"]
    shot_overrides = plan.get("shot_overrides", {})
    remotion_overrides = plan.get("beat_overrides", {})
    qc_overrides = plan.get("qc_overrides", {})
    for beat in sheet["beats"]:
        beat_id = beat["beat_id"]
        rem = beat.get("shot", {}).get("remotion")
        if beat_id in shot_overrides:
            beat["shot"] = json.loads(json.dumps(shot_overrides[beat_id]))
        elif rem:
            if beat_id in remotion_overrides:
                beat["shot"]["remotion"] = json.loads(json.dumps(remotion_overrides[beat_id]))
            elif not rem["pattern"].endswith("916"):
                rem["pattern"] += "916"
        if beat_id in qc_overrides:
            qc = qc_overrides[beat_id]
            if qc is None:
                beat.pop("qc", None)
            else:
                beat["qc"] = json.loads(json.dumps(qc))
    return sheet


def native_browser_flags(existing, overrides):
    """Replace native options; the stock renderer alone supplies concurrency."""
    replaced = {"--fps", "--duration", "--width", "--height", "--timeout", "--concurrency"}
    result = []
    items = list(existing)
    index = 0
    while index < len(items):
        flag = str(items[index])
        key = flag.split("=", 1)[0]
        if key in replaced:
            index += 1
            if "=" not in flag and index < len(items) and not str(items[index]).startswith("--"):
                index += 1
            continue
        result.append(flag)
        index += 1
    return result + list(overrides)


def run(argv, folder, log):
    start = time.perf_counter()
    result = subprocess.run([str(x) for x in argv], cwd=folder,
                            capture_output=True, text=True)
    body = safe(result.stdout + "\n" + result.stderr)
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(body)
    print(json.dumps({"log": log.name, "returncode": result.returncode,
                      "elapsed_s": round(time.perf_counter() - start, 3)}), flush=True)
    if result.returncode:
        print(body[-6000:], flush=True)
        raise RuntimeError("Canonical phase refused: " + log.name)
    return result


def modules():
    sys.path.insert(0, str(TOOLKIT / "runtime/scripts"))
    from build_safety import validate_project, validate_approvals
    return validate_project, validate_approvals


def gate(folder):
    validate_project, validate_approvals = modules()
    sheet = json.loads((folder / "beat_sheet.json").read_text())
    validate_project(sheet)
    validate_approvals(folder, sheet)
    for name in ["FACTCHECK.md", "SHOTLIST.md", "PROMPTS.md"]:
        if not (folder / name).is_file() or not (folder / name).read_text().strip():
            raise RuntimeError("Missing required paperwork: " + name)
    return sheet


def align(model_path):
    """Independent cached Whisper recognition, then the installed word-clock algorithm."""
    sheet = gate(RUNTIME)
    import align as clock
    from faster_whisper import WhisperModel
    model = WhisperModel(str(model_path), device="cpu", compute_type="int8",
                         local_files_only=True, cpu_threads=4)
    words = {"fps": 24, "beats": {}}
    recognized = {"method": "faster-whisper; no initial prompt; English; beam 5",
                  "beats": {}}
    for beat in sheet["beats"]:
        if not beat.get("narration_text"):
            continue
        segments, _ = model.transcribe(str(RUNTIME / beat["audio_file"]),
                                       language="en", word_timestamps=True,
                                       beam_size=5, condition_on_previous_text=False)
        observed = [(w.word.strip(), float(w.start), float(w.end))
                    for segment in segments for w in (segment.words or [])
                    if w.word.strip()]
        if not observed:
            raise RuntimeError("No measured word anchors: " + beat["beat_id"])
        flat = [{"text": x} for x in beat["narration_text"].split()]
        timed = clock.align_words(flat, observed)
        if timed is None:
            raise RuntimeError("Word alignment failed: " + beat["beat_id"])
        words["beats"][beat["beat_id"]] = [
            {"text": w["text"], "startFrame": max(0, round(w["start"] * 24)),
             "endFrame": max(0, round(w["end"] * 24))} for w in timed]
        recognized["beats"][beat["beat_id"]] = [
            {"word": text, "start_s": start, "end_s": end}
            for text, start, end in observed]
    write_json(RUNTIME / "mp3/words.json", words)
    write_json(RUNTIME / "_qc/beat-recognition.json", recognized)
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    cues = []
    for beat in sheet["beats"]:
        rem = beat.get("shot", {}).get("remotion", {})
        props = rem.get("props", {})
        timed = words["beats"].get(beat["beat_id"], [])
        haystack = [norm(w["text"]) for w in timed]
        for item in props.get("items", []):
            needle = [norm(x) for x in item["cue_phrase"].split()]
            starts = [i for i in range(len(haystack) - len(needle) + 1)
                      if haystack[i:i + len(needle)] == needle]
            if len(starts) != 1:
                raise RuntimeError("Ambiguous or absent cue: " + item["cue_phrase"])
            item["cueFrame"] = timed[starts[0]]["startFrame"]
            cues.append({"beat": beat["beat_id"], "phrase": item["cue_phrase"],
                         "frame": item["cueFrame"]})
        if beat["beat_id"] == "B02RESULTS" and "rows" in props:
            for row, phrase in zip(props["rows"], ["In the preregistered comparison", "Across separate fresh worlds"]):
                needle = [norm(x) for x in phrase.split()]
                matches = [i for i in range(len(haystack)-len(needle)+1)
                           if haystack[i:i+len(needle)] == needle]
                if len(matches) != 1:
                    raise RuntimeError("Results cue missing")
                row["at"] = timed[matches[0]]["startFrame"] / 24
    sync_portrait_plan(sheet)
    write_json(RUNTIME / "beat_sheet.json", sheet)
    write_json(RUNTIME / "_qc/reveal-cues.json", {"fps": 24, "cues": cues})
    print("Independent beat recognition and measured cue alignment complete", flush=True)


def pause_cues():
    """Keep measured pause cues; revised beats retain current sheet cue frames."""
    sheet = gate(RUNTIME)
    pauses = json.loads((RUNTIME / "_qc/measured-pauses.json").read_text())
    selected = {
        "B01SHIFT": [3.305875, 7.343833, 10.400917, 12.586708],
        "B03CERT": [4.319083, 6.400083, 8.704583],
        "B05EXPLORE": [3.427, 6.739208, 13.813],
        "B07NEXT": [2.355167, 4.422833, 7.69475],
    }
    revised = {"B02RESULTS", "B06RL"}
    receipt = {"method": "Unchanged beats retain measured natural-pause reveals; revised beats retain the current measured sheet cueFrame values",
               "measurement": "Unchanged beats: ffmpeg silencedetect, -35 dB, minimum 0.08 s; revised beats: current sheet frame anchors",
               "fps": 24, "cues": []}
    for beat in sheet["beats"]:
        beat_id = beat["beat_id"]
        if beat_id not in selected and beat_id not in revised:
            continue
        if (beat_id == "B06RL" and
                beat.get("shot", {}).get("manim", {}).get("source_file") == "landscape_cards.py"):
            # This episode-owned scene freezes the same measured reveal frames.
            continue
        items = beat["shot"]["remotion"]["props"]["items"]
        if beat_id in revised:
            duration = beat.get("render_duration_s", beat.get("actual_duration_s", beat.get("estimated_duration_s")))
            for item in items:
                frame = item["cueFrame"]
                if not isinstance(frame, int) or frame < 0 or frame >= round(duration * 24):
                    raise RuntimeError("Current revised-beat cue is outside its narration clock")
                receipt["cues"].append({"beat": beat_id, "phrase": item["cue_phrase"],
                                       "frame": frame, "source": "current_sheet_cueFrame"})
            continue
        ends = [end for start, end in pauses[beat_id]["pauses"]]
        if len(items) != len(selected[beat_id]):
            raise RuntimeError("Pause cue/card count mismatch")
        for item, seconds in zip(items, selected[beat_id]):
            if seconds and not any(abs(seconds-end) < .001 for end in ends):
                raise RuntimeError("Cue does not bind a measured pause")
            item["cueFrame"] = round(seconds * 24)
            receipt["cues"].append({"beat": beat_id, "phrase": item["cue_phrase"],
                                   "pause_end_s": seconds, "frame": item["cueFrame"]})
    sync_portrait_plan(sheet)
    write_json(RUNTIME / "beat_sheet.json", sheet)
    write_json(RUNTIME / "_qc/reveal-cues.json", receipt)
    print("Measured pause cues retained; revised sheet cue frames preserved", flush=True)


def prepare():
    sheet = gate(RUNTIME)
    for aspect in ["landscape", "portrait"]:
        folder = RUNTIME / aspect
        if folder.exists():
            raise RuntimeError("Refusing to overwrite an aspect runtime")
        folder.mkdir()
        for name in ["FACTCHECK.md", "SHOTLIST.md", "PROMPTS.md", "SOURCES.md", "SCRIPT.md", "credit_scene.py", "portrait_cards.py", "landscape_cards.py"]:
            shutil.copy2(RUNTIME / name, folder / name)
        shutil.copytree(RUNTIME / "mp3", folder / "mp3")
        shutil.copytree(RUNTIME / "assets", folder / "assets")
        current = json.loads(json.dumps(sheet))
        portrait = aspect == "portrait"
        current["metadata"]["aspect_ratio"] = "9:16" if portrait else "16:9"
        current["metadata"]["target_resolution"] = {
            "width": 2160 if portrait else 3840,
            "height": 3840 if portrait else 2160}
        if portrait:
            apply_portrait_plan(current)
        write_json(folder / "beat_sheet.json", current)
    print("Independent native aspect folders prepared", flush=True)


def preflight(folder):
    gate(folder)
    for name in ["beat_lint.py", "gate_shape.py"]:
        run([sys.executable, TOOLKIT / "runtime/qc" / name, folder / "beat_sheet.json"],
            folder, folder / "_qc" / (name + ".log"))


def replay_plate(folder):
    """Enlarge genuine metric pixels from each separately captured native aspect."""
    from PIL import Image, ImageDraw, ImageFont
    portrait = folder.name == "portrait"
    width, height = (2160, 3840) if portrait else (3840, 2160)
    source_name = ("replay-1013-finish-portrait-scorecards.png" if portrait
                   else "replay-1013-finish-wide-scorecards.png")
    source_path = folder / "assets" / source_name
    source = Image.open(source_path).convert("RGB")
    target = 1840 if portrait else 3320
    original_size = list(source.size)
    resized_height = round(source.height * target / source.width)
    source = source.resize((target, resized_height), Image.Resampling.LANCZOS)
    base = Image.new("RGB", (width, height), "#FFFFFF")
    paste_xy = ((width - target) // 2, 1350 if portrait else 900)
    base.paste(source, paste_xy)
    canvas = Image.new("RGB", (width, height), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)
    fonts = list((TOOLKIT / "runtime").rglob("EBGaramond-Regular.ttf"))
    if not fonts:
        raise RuntimeError("Readable serif font missing")
    font = lambda size: ImageFont.truetype(str(fonts[0]), size)
    ink = "#3D3929"
    def center(text, y, size, x=None):
        box = draw.textbbox((0, 0), text, font=font(size))
        if box[2] - box[0] > width * .84:
            raise RuntimeError("Replay label exceeds eight-percent safe margins")
        draw.text(((width / 2 if x is None else x) - (box[2] - box[0]) / 2, y), text,
                  font=font(size), fill=ink)
    if portrait:
        center("Same world", 320, 200)
        center("Two PUSH repeats", 560, 180)
        center("EXPLORATORY", 800, 160)
        center("PUSH repeat 1", 1100, 160)
        center("PUSH repeat 2", 2200, 160)
        rois = [(196, 1399, 1175, 1783), (196, 2024, 1175, 2408)]
        placements = [(230, 1350), (230, 2450)]
        block_width = 1700
        center("Same pushed-update setup", 3060, 175)
    else:
        center("Same world, two PUSH repeats", 230, 150)
        center("EXPLORATORY · actual replay scorecards", 480, 100)
        center("PUSH repeat 1", 700, 120, 1090)
        center("PUSH repeat 2", 700, 120, 2750)
        rois = [(287, 938, 1156, 1281), (1971, 938, 2840, 1281)]
        placements = [(340, 900), (2000, 900)]
        block_width = 1500
        center("Both runs used pushed updates on the same world.", 1700, 100)
    crops = []
    for repeat, (roi, placement) in enumerate(zip(rois, placements), 1):
        metric = base.crop(roi)
        scale = block_width / metric.width
        block_height = round(metric.height * scale)
        metric = metric.resize((block_width, block_height), Image.Resampling.LANCZOS)
        x, y = placement
        if x < width * .08 or x + block_width > width * .92 or y + block_height > height * .92:
            raise RuntimeError("Replay metric crop exceeds safe frame")
        canvas.paste(metric, placement)
        crops.append({"repeat": repeat, "production_base_roi": list(roi),
                      "scale": scale, "output_xy": list(placement),
                      "output_size": [block_width, block_height]})
    (folder / "media").mkdir(exist_ok=True)
    path = folder / "media/B04REPLAY.png"
    if path.exists():
        raise RuntimeError("Refusing to overwrite a replay plate")
    canvas.save(path)
    write_json(folder / "_qc/replay-plate.json", {
        "method": "Authentic aspect-specific metric focus crops; UI values not redrawn",
        "width": width, "height": height, "sha256": digest(path),
        "source_asset": source_name, "source_sha256": digest(source_path),
        "source_original_size": original_size,
        "production_base": {"size": [width, height], "source_width": target,
                            "source_height": resized_height, "source_xy": list(paste_xy)},
        "metric_crops": crops,
        "labels": "Both PUSH repeats; exploratory consistency illustration"})


def render_manim_body(folder, beat, receipt, receipt_path):
    """Render one native body scene, then verify its exact silent frame clock."""
    gate(folder)
    beat_id = beat["beat_id"]
    if beat_id == "B99CREDIT":
        raise RuntimeError("The silent credit uses its separate strict renderer")
    spec = beat["shot"]["manim"]
    name = Path(spec["source_file"])
    if name.name != str(name) or name.suffix != ".py":
        raise RuntimeError("Manim body source must be an episode-owned Python filename")
    source = folder / name
    if not source.is_file():
        raise RuntimeError("Episode-owned Manim body source is missing")
    portrait = folder.name == "portrait"
    width, height = (2160, 3840) if portrait else (3840, 2160)
    frames = math.ceil(float(beat["actual_duration_s"]) * 24 - 1e-8)
    if frames <= 0:
        raise RuntimeError("Manim body must have a positive frame duration")
    binding = {"kind": "manim", "source_file": name.name,
               "source_sha256": digest(source), "scene_class": spec["scene_class"],
               "shot": beat["shot"], "cues": beat.get("cues", []),
               "duration_s": beat["actual_duration_s"],
               "frames": frames, "fps": 24, "width": width, "height": height}
    binding_sha = hashlib.sha256(json.dumps(binding, sort_keys=True).encode()).hexdigest()
    target = folder / "manim" / (beat_id + ".mp4")
    def probe(path):
        details = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-count_frames", "-show_streams",
             "-of", "json", str(path)], text=True))
        videos = [x for x in details["streams"] if x["codec_type"] == "video"]
        if len(videos) != 1 or any(x["codec_type"] == "audio" for x in details["streams"]):
            raise RuntimeError("Manim body must contain exactly one silent video stream")
        video = videos[0]
        if ((video["width"], video["height"]) != (width, height)
                or Fraction(video["avg_frame_rate"]) != 24):
            raise RuntimeError("Manim body native dimensions or frame rate mismatch")
        return int(video.get("nb_read_frames") or video["nb_frames"])
    previous = receipt.get(beat_id, {})
    if (previous.get("binding_sha256") == binding_sha and target.is_file()
            and previous.get("sha256") == digest(target)):
        if probe(target) != frames:
            raise RuntimeError("Cached Manim body frame clock differs")
        print("Verified existing visual: " + beat_id, flush=True)
        return
    revision = folder / "manim-work" / (beat_id + "-" + str(time.time_ns()))
    revision.mkdir(parents=True)
    if target.exists():
        shutil.copy2(target, revision / "previous-body.mp4")
    run([sys.executable, "-m", "manim", "-qk", "--fps", "24", "-r",
         f"{width},{height}", "--disable_caching", "--media_dir", revision,
         source, spec["scene_class"]], folder, folder / "_qc" / (beat_id + "-manim.log"))
    candidates = list((revision / "videos").rglob(spec["scene_class"] + ".mp4"))
    if len(candidates) != 1:
        raise RuntimeError("Manim body output is absent or ambiguous")
    candidate = candidates[0]
    observed = probe(candidate)
    if abs(observed - frames) > 1:
        raise RuntimeError("Manim body differs by more than one final frame")
    conformed = candidate
    if observed != frames:
        # Only the final frame may be cloned or removed; narration is untouched.
        filters = []
        if observed == frames - 1:
            filters.append("tpad=stop_mode=clone:stop_duration=0.041666666667")
        filters.extend([f"trim=end_frame={frames}", "setpts=N/(24*TB)"])
        conformed = revision / "exact-clock.mp4"
        run(["ffmpeg", "-v", "error", "-i", candidate, "-an", "-vf",
             ",".join(filters), "-frames:v", str(frames), "-r", "24",
             "-fps_mode", "cfr", "-c:v", "libx264", "-preset", "medium",
             "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", conformed],
            folder, folder / "_qc" / (beat_id + "-clock.log"))
    if probe(conformed) != frames:
        raise RuntimeError("Manim body exact frame clock verification failed")
    target.parent.mkdir(exist_ok=True)
    shutil.copy2(conformed, target)
    if digest(conformed) != digest(target) or probe(target) != frames:
        raise RuntimeError("Manim body copy verification failed")
    receipt[beat_id] = {"binding_sha256": binding_sha, "sha256": digest(target),
                        "observed_frames": observed,
                        "final_frame_adjustment": frames - observed, **binding}
    write_json(receipt_path, receipt)


def render_credit(folder, sheet, receipt, receipt_path):
    """Render one complete silent credit after the sequential Remotion beats."""
    gate(folder)
    beat = next(b for b in sheet["beats"] if b["beat_id"] == "B99CREDIT")
    spec = beat["shot"]["manim"]
    name = Path(spec["source_file"])
    if name.name != str(name):
        raise RuntimeError("Credit source must be an episode-owned filename")
    source = folder / name
    if not source.is_file():
        raise RuntimeError("Episode-owned credit source is missing")
    portrait = folder.name == "portrait"
    width, height = (2160, 3840) if portrait else (3840, 2160)
    frames = math.ceil(float(beat["actual_duration_s"]) * 24 - 1e-8)
    if frames != 72 or beat.get("narration_text") or beat.get("audio_policy") != "silence":
        raise RuntimeError("Credit must be exactly three seconds of silence")
    binding = {"kind": "manim", "source_file": name.name,
               "source_sha256": digest(source), "scene_class": spec["scene_class"],
               "frames": frames, "fps": 24, "width": width, "height": height}
    binding_sha = hashlib.sha256(json.dumps(binding, sort_keys=True).encode()).hexdigest()
    target = folder / "manim" / "B99CREDIT.mp4"
    def verify(path):
        details = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)],
            text=True))
        video = next(x for x in details["streams"] if x["codec_type"] == "video")
        if ((video["width"], video["height"]) != (width, height)
                or Fraction(video["avg_frame_rate"]) != 24
                or int(video["nb_frames"]) != frames
                or any(x["codec_type"] == "audio" for x in details["streams"])):
            raise RuntimeError("Native silent credit format or clock mismatch")
    previous = receipt.get("B99CREDIT", {})
    if (previous.get("binding_sha256") == binding_sha and target.is_file()
            and previous.get("sha256") == digest(target)):
        verify(target)
        print("Verified existing visual: B99CREDIT", flush=True)
        return
    revision = folder / "manim-work" / ("credit-" + str(time.time_ns()))
    revision.mkdir(parents=True)
    if target.exists():
        shutil.copy2(target, revision / "previous-credit.mp4")
    run([sys.executable, "-m", "manim", "-qk", "--fps", "24", "-r",
         f"{width},{height}", "--disable_caching", "--media_dir", revision,
         source, spec["scene_class"]], folder, folder / "_qc/credit-render.log")
    candidates = list((revision / "videos").rglob(spec["scene_class"] + ".mp4"))
    if len(candidates) != 1:
        raise RuntimeError("Credit renderer output is absent or ambiguous")
    verify(candidates[0])
    target.parent.mkdir(exist_ok=True)
    shutil.copy2(candidates[0], target)
    if digest(candidates[0]) != digest(target):
        raise RuntimeError("Credit copy digest mismatch")
    verify(target)
    receipt["B99CREDIT"] = {"binding_sha256": binding_sha,
                            "sha256": digest(target), **binding}
    write_json(receipt_path, receipt)


def render(folder):
    sheet = gate(folder)
    import remotion_scenes
    original_flags = remotion_scenes.browser_flags
    receipt_path = folder / "_qc/render-manifest.json"
    receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else {}
    for beat in sheet["beats"]:
        if beat.get("shot", {}).get("manim") and beat["beat_id"] != "B99CREDIT":
            render_manim_body(folder, beat, receipt, receipt_path)
            continue
        if not beat.get("shot", {}).get("remotion"):
            continue
        # Supported native CLI overrides avoid the stock ten-second card limit.
        # Existing scale=2 supersamples the target half-size to true native 4K.
        portrait = folder.name == "portrait"
        frames = math.ceil(float(beat["actual_duration_s"]) * 24 - 1e-8)
        binding = {"pattern": beat["shot"]["remotion"]["pattern"],
                   "props": beat["shot"]["remotion"]["props"], "frames": frames,
                   "fps": 24, "width": 2160 if portrait else 3840,
                   "height": 3840 if portrait else 2160}
        binding_sha = hashlib.sha256(json.dumps(binding, sort_keys=True).encode()).hexdigest()
        video = folder / "media" / (beat["beat_id"] + ".mp4")
        old = receipt.get(beat["beat_id"])
        if old and old["binding_sha256"] == binding_sha and video.is_file() and digest(video) == old["sha256"]:
            print("Verified existing visual: " + beat["beat_id"], flush=True)
            continue
        remotion_scenes.browser_flags = lambda: native_browser_flags(original_flags(), [
            "--fps=24", f"--duration={frames}",
            "--timeout=120000",
            "--width=1080" if portrait else "--width=1920",
            "--height=1920" if portrait else "--height=1080"])
        try:
            message = remotion_scenes.render_beat(folder, beat, False)
        finally:
            remotion_scenes.browser_flags = original_flags
        print(safe(message), flush=True)
        if not message.startswith("ok:"):
            raise RuntimeError("Canonical renderer refused " + beat["beat_id"])
        receipt[beat["beat_id"]] = {"binding_sha256": binding_sha,
                                    "sha256": digest(video), **binding}
        write_json(receipt_path, receipt)
        remotion_scenes.stamp(beat, folder, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        write_json(folder / "beat_sheet.json", sheet)
    render_credit(folder, sheet, receipt, receipt_path)
    plate = folder / "media/B04REPLAY.png"
    if not plate.exists():
        replay_plate(folder)
    else:
        plate_receipt = json.loads((folder / "_qc/replay-plate.json").read_text())
        if plate_receipt["sha256"] != digest(plate):
            raise RuntimeError("Existing replay plate integrity mismatch")


def compile_final(folder):
    gate(folder)
    # Preserve the complete, unmodified canonical final entry point and its gates.
    # Absolute neutral scratch concat/receipt paths are not public source files.
    run([TOOLKIT / "art", "final", folder, "--height",
         "3840" if folder.name == "portrait" else "2160", "--fps", "24",
         "--out", folder / "exports"], folder, folder / "_qc/final.log")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["align", "pause-cues", "prepare", "preflight", "render", "compile"])
    parser.add_argument("--aspect", choices=["landscape", "portrait"], default="landscape")
    parser.add_argument("--model", type=Path)
    args = parser.parse_args()
    os.environ.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                       "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "2",
                       "npm_config_offline": "true", "npm_config_update_notifier": "false",
                       "npm_config_logs_max": "0",
                       "npm_config_cache": str(RUNTIME / "_npm-cache")})
    os.environ["PATH"] = str(TOOLKIT / ".venv/bin") + os.pathsep + os.environ["PATH"]
    if hasattr(os, "sched_setaffinity"):
        os.sched_setaffinity(0, set(sorted(os.sched_getaffinity(0))[:2]))
    if args.phase == "align":
        if not args.model:
            parser.error("--model must identify the checked local Whisper model")
        align(args.model)
    elif args.phase == "prepare":
        prepare()
    elif args.phase == "pause-cues":
        pause_cues()
    else:
        folder = RUNTIME / args.aspect
        {"preflight": preflight, "render": render, "compile": compile_final}[args.phase](folder)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("BUILD REFUSED:", safe(str(error)), flush=True)
        raise SystemExit(2)
