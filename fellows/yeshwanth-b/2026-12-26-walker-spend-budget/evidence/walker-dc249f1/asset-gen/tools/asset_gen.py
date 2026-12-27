#!/usr/bin/env python3
"""Asset Generator CLI - creates images (Gemini / xAI Grok) and GLBs (Tripo3D).

Subcommands:
  image     Generate a PNG from a prompt (Gemini 5-15¢ or Grok 2¢)
  video     Generate MP4 video from prompt + reference image (5¢/sec, Grok)
  glb       Convert a PNG to a static GLB (30¢ default, 60¢ hd)
  rig       Convert a PNG to a rigged biped GLB (preset + 25¢)
  retarget  Apply a biped preset animation to a rigged GLB (10¢)
  resume    Resume a timed-out Tripo3D job (glb/rig/retarget) from its sidecar; never re-buys a finished step
  ledger    Print the sources table and total spend from design/asset-ledger.jsonl

Output: JSON to stdout (`ledger` prints Markdown). Progress to stderr.
Every call that saves a file or spends money appends a record to the ledger.
ASSET_GEN_BUDGET_CENTS, if set, refuses a paid call that would take the ledger's
total over it.
"""

import argparse
import base64
import io
import json
import os
import sys
from pathlib import Path

import requests
import xai_sdk
from google import genai
from google.genai import types
from PIL import Image

import ledger
from tripo3d import (
    MODEL_V31,
    TaskFailed,
    create_image_to_model_task,
    create_prerigcheck_task,
    create_retarget_task,
    create_rig_task,
    download_model,
    poll_task,
)

TOOLS_DIR = Path(__file__).parent

VIDEO_MODEL = "grok-imagine-video"
VIDEO_COST_PER_SEC = 5  # cents

QUALITY_PRESETS = {
    "default": {
        "face_limit": 30000,
        "geometry_quality": "standard",
        "texture_quality": "standard",
        "cost_cents": 30,
    },
    "hd": {
        "face_limit": None,
        "geometry_quality": "detailed",
        "texture_quality": "detailed",
        "cost_cents": 60,
    },
}

RIG_COST_CENTS = 25
RETARGET_COST_CENTS = 10


_ARGS: argparse.Namespace | None = None  # the running command, for its ledger record


def result_json(ok: bool, path: str | None = None, cost_cents: int = 0, error: str | None = None):
    d = {"ok": ok, "cost_cents": cost_cents}
    if path:
        d["path"] = path
    if error:
        d["error"] = error
    print(json.dumps(d))
    if _ARGS is not None and (ok or cost_cents):
        ledger.append(_ledger_record(_ARGS, d))


BUDGET_VAR = "ASSET_GEN_BUDGET_CENTS"


def _budget_cents() -> int | None:
    """The user's spend budget, or None when unset. Raises ValueError if it is not whole cents."""
    raw = os.environ.get(BUDGET_VAR, "").strip()
    if not raw:
        return None
    if not raw.isdecimal():
        raise ValueError(f"{BUDGET_VAR} must be a whole number of cents (200 = $2.00), got {raw!r}")
    return int(raw)


def _check_budget(cost: int) -> None:
    """Exit before a paid call that would take recorded spend over the budget.

    Parallel calls can each pass before either is recorded, so spend can overshoot
    by at most the price of the calls in flight.
    """
    try:
        budget = _budget_cents()
        if budget is None:
            return
        spent = ledger.spent(ledger.read()) if ledger.LEDGER_PATH.exists() else 0
    except (OSError, ValueError) as e:
        result_json(False, error=f"Budget check failed, no call made: {e}")
        sys.exit(1)
    if spent + cost > budget:
        result_json(False, error=(
            f"Budget: this call costs {cost}¢; {spent}¢ of {budget}¢ spent, {max(budget - spent, 0)}¢ left. "
            f"Ask the user to raise {BUDGET_VAR}."))
        sys.exit(1)


def _ledger_record(args, result: dict) -> dict:
    """Provenance for one call: what made the file, from what, for how much."""
    cmd = args.command
    rec = {"command": cmd, "ok": result["ok"], "path": result.get("path") or args.output,
           "cost_cents": result["cost_cents"]}
    if cmd == "image":
        rec |= {"provider": "Google" if args.model == "gemini" else "xAI",
                "model": GEMINI_MODEL if args.model == "gemini" else GROK_MODEL,
                "prompt": args.prompt, "refs": [args.image] if args.image else [],
                "params": {"size": args.size, "aspect_ratio": args.aspect_ratio}}
    elif cmd == "video":
        rec |= {"provider": "xAI", "model": VIDEO_MODEL, "prompt": args.prompt, "refs": [args.image],
                "params": {"duration": args.duration, "resolution": args.resolution}}
    elif cmd in ("glb", "rig"):
        rec |= {"provider": "Tripo3D",
                "model": f"tripo3d {MODEL_V31}" + (" + animate_rig biped" if cmd == "rig" else ""),
                "refs": [args.image],
                "params": {"quality": args.quality, "pbr": args.pbr, "face_limit": args.face_limit}}
    elif cmd == "retarget":
        rec |= {"provider": "Tripo3D", "model": "tripo3d animate_retarget", "refs": [args.rigged],
                "params": {"animation": args.animation}}
    elif cmd == "resume":
        rec["provider"] = "Tripo3D"
        try:
            rec |= _read_sidecar(Path(args.output)).get("source", {})
        except (OSError, ValueError):
            pass
    if result.get("error"):
        rec["error"] = result["error"]
    return rec


# --- Image backends ---

GEMINI_MODEL = "gemini-3.1-flash-image-preview"
GEMINI_SIZES = ["512", "1K", "2K", "4K"]
GEMINI_COSTS = {"512": 5, "1K": 7, "2K": 10, "4K": 15}
GEMINI_ASPECT_RATIOS = [
    "1:1", "1:4", "1:8", "2:3", "3:2", "3:4", "4:1", "4:3",
    "4:5", "5:4", "8:1", "9:16", "16:9", "21:9",
]

GROK_MODEL = "grok-imagine-image"  # 2¢ flat
GROK_COST = 2
GROK_SIZES = ["1K", "2K"]
GROK_ASPECT_RATIOS = [
    "1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3",
    "2:1", "1:2", "19.5:9", "9:19.5", "20:9", "9:20", "auto",
]

ALL_SIZES = ["512", "1K", "2K", "4K"]
ALL_ASPECT_RATIOS = sorted(set(GEMINI_ASPECT_RATIOS + GROK_ASPECT_RATIOS))


def _mime_for_image(path: Path) -> str:
    """Detect image MIME type from file extension."""
    return {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".png": "image/png", ".webp": "image/webp",
    }.get(path.suffix.lower(), "image/png")


def _image_data_uri(image_path: Path) -> str:
    """Load image and return as base64 data URI."""
    b64 = base64.b64encode(image_path.read_bytes()).decode()
    mime = _mime_for_image(image_path)
    return f"data:{mime};base64,{b64}"


def _generate_gemini(args, output: Path, cost: int):
    config = types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(
            image_size=args.size,
            aspect_ratio=args.aspect_ratio,
        ),
    )

    contents = []
    if args.image:
        ref_path = Path(args.image)
        if not ref_path.exists():
            result_json(False, error=f"Reference image not found: {ref_path}")
            sys.exit(1)
        contents.append(types.Part.from_bytes(data=ref_path.read_bytes(), mime_type=_mime_for_image(ref_path)))
    contents.append(args.prompt)

    charged = 0
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config=config,
        )

        if response.parts is None:
            reason = "unknown"
            if response.candidates and response.candidates[0].finish_reason:
                reason = response.candidates[0].finish_reason
            result_json(False, error=f"Generation blocked (reason: {reason})")
            sys.exit(1)

        data = next((p.inline_data.data for p in response.parts if p.inline_data is not None), None)
        if data is None:
            result_json(False, error="No image returned")
            sys.exit(1)
        charged = cost
        # Re-encode as real PNG (Gemini may return JPEG data)
        Image.open(io.BytesIO(data)).save(output, format="PNG")
    except Exception as e:
        result_json(False, error=str(e), cost_cents=charged)
        sys.exit(1)

    print(f"Saved: {output}", file=sys.stderr)
    result_json(True, path=str(output), cost_cents=cost)


def _generate_grok(args, output: Path, cost: int):
    image_url = None
    if args.image:
        ref_path = Path(args.image)
        if not ref_path.exists():
            result_json(False, error=f"Reference image not found: {ref_path}")
            sys.exit(1)
        image_url = _image_data_uri(ref_path)

    charged = 0
    try:
        client = xai_sdk.Client()
        resp = client.image.sample(
            prompt=args.prompt,
            model=GROK_MODEL,
            image_url=image_url,
            aspect_ratio=args.aspect_ratio,
            resolution=args.size.lower(),
        )
        charged = cost
        # xAI returns JPEG; convert to real PNG
        img = Image.open(io.BytesIO(resp.image))
        img.save(output, format="PNG")
    except Exception as e:
        result_json(False, error=str(e), cost_cents=charged)
        sys.exit(1)

    print(f"Saved: {output}", file=sys.stderr)
    result_json(True, path=str(output), cost_cents=cost)


def cmd_image(args):
    backend = args.model
    size = args.size

    if backend == "gemini":
        if size not in GEMINI_SIZES:
            result_json(False, error=f"Gemini does not support size {size}. Use: {', '.join(GEMINI_SIZES)}")
            sys.exit(1)
        cost = GEMINI_COSTS[size]
    else:
        if size not in GROK_SIZES:
            result_json(False, error=f"Grok does not support size {size}. Use: {', '.join(GROK_SIZES)}")
            sys.exit(1)
        cost = GROK_COST

    _check_budget(cost)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    label = f"{backend} {size} {args.aspect_ratio}"
    if args.image:
        label += " (image-to-image)"
    print(f"Generating image ({label})...", file=sys.stderr)

    if backend == "gemini":
        _generate_gemini(args, output, cost)
    else:
        _generate_grok(args, output, cost)


def cmd_video(args):
    cost = args.duration * VIDEO_COST_PER_SEC
    _check_budget(cost)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    image_path = Path(args.image)
    if not image_path.exists():
        result_json(False, error=f"Reference image not found: {image_path}")
        sys.exit(1)

    print(f"Generating {args.duration}s video ({args.resolution})...", file=sys.stderr)
    image_url = _image_data_uri(image_path)

    charged = 0
    url = None
    try:
        client = xai_sdk.Client()
        resp = client.video.generate(
            prompt=args.prompt,
            model=VIDEO_MODEL,
            image_url=image_url,
            duration=args.duration,
            aspect_ratio="1:1",
            resolution=args.resolution,
        )
        charged = cost
        url = resp.url
        # Download MP4
        print("  Downloading video...", file=sys.stderr)
        dl = requests.get(url, timeout=120)
        dl.raise_for_status()
        output.write_bytes(dl.content)
    except Exception as e:
        if isinstance(e, TimeoutError):
            charged = cost  # accepted and still rendering on the server
        hint = f". The video is paid for; download it from {url}" if url else ""
        result_json(False, error=f"{e}{hint}", cost_cents=charged)
        sys.exit(1)

    print(f"Saved: {output}", file=sys.stderr)
    result_json(True, path=str(output), cost_cents=cost)


def _sidecar_path(output: Path) -> Path:
    return output.with_suffix(output.suffix + ".tripo.json")


def _write_sidecar(output: Path, data: dict) -> None:
    _sidecar_path(output).write_text(json.dumps(data, indent=2) + "\n")


def _read_sidecar(path: Path) -> dict:
    sc = _sidecar_path(path)
    if not sc.exists():
        raise FileNotFoundError(f"Sidecar not found: {sc} (run `rig` first)")
    return json.loads(sc.read_text())


def _resolve_preset(name: str) -> dict:
    if name not in QUALITY_PRESETS:
        result_json(False, error=f"Unknown quality: {name}. Use: {', '.join(QUALITY_PRESETS)}")
        sys.exit(1)
    return QUALITY_PRESETS[name]


def _new_sidecar(args, **fields) -> dict:
    """`source` lets a resume record provenance if the first process died before writing any."""
    rec = _ledger_record(args, {"ok": False, "cost_cents": 0})
    return {**fields, "status": "pending", "recorded_cents": 0,
            "source": {k: rec[k] for k in ("model", "refs", "params")}}


def _charged_cents(sidecar: dict) -> int:
    """What Tripo3D has charged for this job: every accepted task except a failed one, which it refunds."""
    prices = {
        "image_to_model_task_id": QUALITY_PRESETS[sidecar.get("preset", "default")]["cost_cents"],
        "animate_rig_task_id": RIG_COST_CENTS,
        "animate_retarget_task_id": RETARGET_COST_CENTS,
    }
    if sidecar.get("kind") == "anim":
        del prices["animate_rig_task_id"]  # the source rig, charged to its own job
    return sum(cents for key, cents in prices.items()
               if sidecar.get(key) and sidecar[key] != sidecar.get("failed_task_id"))


def _settle(output: Path, sidecar: dict) -> int:
    """Cents charged but not yet in the ledger; marks them recorded, so each charge is reported once."""
    charged = _charged_cents(sidecar)
    due = max(charged - sidecar.get("recorded_cents", 0), 0)
    if charged or "failed_task_id" in sidecar:
        sidecar["recorded_cents"] = sidecar.get("recorded_cents", 0) + due
        try:
            _write_sidecar(output, sidecar)
        except OSError as e:
            print(f"WARNING: could not write {_sidecar_path(output)}: {e}", file=sys.stderr)
    return due


def _finish_task(output: Path, sidecar: dict) -> None:
    sidecar["status"] = "complete"
    cost = _settle(output, sidecar)
    print(f"Saved: {output}", file=sys.stderr)
    result_json(True, path=str(output), cost_cents=cost)


def _fail_task(output: Path, sidecar: dict, e: Exception) -> None:
    error = str(e)
    if isinstance(e, TaskFailed):
        sidecar["failed_task_id"] = e.task_id
    elif _charged_cents(sidecar):
        error += f". The submitted task is paid for; do not resubmit. Resume with: asset_gen.py resume -o {output}"
    result_json(False, error=error, cost_cents=_settle(output, sidecar))
    sys.exit(1)


def cmd_glb(args):
    image_path = Path(args.image)
    if not image_path.exists():
        result_json(False, error=f"Image not found: {image_path}")
        sys.exit(1)

    preset = _resolve_preset(args.quality)
    _check_budget(preset["cost_cents"])

    face_limit = args.face_limit if args.quality == "default" else preset["face_limit"]

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print(f"Generating GLB (quality={args.quality}, pbr={args.pbr}, face_limit={face_limit})...", file=sys.stderr)

    sidecar = _new_sidecar(
        args,
        kind="mesh",
        preset=args.quality,
        pbr=args.pbr,
    )
    try:
        task_id = create_image_to_model_task(
            image_path,
            face_limit=face_limit,
            pbr=args.pbr,
            geometry_quality=preset["geometry_quality"],
            texture_quality=preset["texture_quality"],
        )
        print(f"  image_to_model: {task_id}", file=sys.stderr)
        sidecar["image_to_model_task_id"] = task_id
        _write_sidecar(output, sidecar)

        result = poll_task(task_id)
        download_model(result, output)
    except Exception as e:
        _fail_task(output, sidecar, e)

    _finish_task(output, sidecar)


def cmd_rig(args):
    image_path = Path(args.image)
    if not image_path.exists():
        result_json(False, error=f"Image not found: {image_path}")
        sys.exit(1)

    preset = _resolve_preset(args.quality)
    total_cost = preset["cost_cents"] + RIG_COST_CENTS
    _check_budget(total_cost)

    face_limit = args.face_limit if args.quality == "default" else preset["face_limit"]

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print(f"Generating rigged GLB (quality={args.quality}, face_limit={face_limit})...", file=sys.stderr)

    sidecar = _new_sidecar(
        args,
        kind="rig",
        preset=args.quality,
        pbr=args.pbr,
        rig_type="biped",
    )
    try:
        gen_id = create_image_to_model_task(
            image_path,
            face_limit=face_limit,
            pbr=args.pbr,
            geometry_quality=preset["geometry_quality"],
            texture_quality=preset["texture_quality"],
        )
        print(f"  image_to_model: {gen_id}", file=sys.stderr)
        sidecar["image_to_model_task_id"] = gen_id
        sidecar["stage"] = "image_to_model"
        _write_sidecar(output, sidecar)
        poll_task(gen_id)

        check_id = create_prerigcheck_task(gen_id)
        print(f"  animate_prerigcheck: {check_id}", file=sys.stderr)
        sidecar["prerigcheck_task_id"] = check_id
        sidecar["stage"] = "prerigcheck"
        _write_sidecar(output, sidecar)
        check_result = poll_task(check_id)
        check_out = check_result.get("output", {})
        rig_type = check_out.get("rig_type")
        if rig_type != "biped":
            result_json(False, error=(
                f"Rig pipeline is biped-only; prerigcheck reported rig_type={rig_type!r}. "
                f"Use `glb` for non-biped characters."
            ), cost_cents=_settle(output, sidecar))
            sys.exit(1)

        rig_id = create_rig_task(gen_id, rig_type="biped")
        print(f"  animate_rig: {rig_id}", file=sys.stderr)
        sidecar["animate_rig_task_id"] = rig_id
        sidecar["stage"] = "animate_rig"
        _write_sidecar(output, sidecar)
        rig_result = poll_task(rig_id)
        download_model(rig_result, output)
    except Exception as e:
        _fail_task(output, sidecar, e)

    _finish_task(output, sidecar)


def cmd_retarget(args):
    rigged = Path(args.rigged)
    if not rigged.exists():
        result_json(False, error=f"Rigged GLB not found: {rigged}")
        sys.exit(1)

    try:
        rigged_sidecar = _read_sidecar(rigged)
    except FileNotFoundError as e:
        result_json(False, error=str(e))
        sys.exit(1)

    rig_task_id = rigged_sidecar.get("animate_rig_task_id")
    if not rig_task_id or rigged_sidecar.get("kind") != "rig":
        result_json(False, error=f"Sidecar for {rigged} is not a rig output")
        sys.exit(1)

    _check_budget(RETARGET_COST_CENTS)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print(f"Retargeting ({args.animation})...", file=sys.stderr)

    sidecar = _new_sidecar(
        args,
        kind="anim",
        animate_rig_task_id=rig_task_id,
        animation=args.animation,
    )
    try:
        task_id = create_retarget_task(rig_task_id, args.animation)
        print(f"  animate_retarget: {task_id}", file=sys.stderr)
        sidecar["animate_retarget_task_id"] = task_id
        _write_sidecar(output, sidecar)
        result = poll_task(task_id)
        download_model(result, output)
    except Exception as e:
        _fail_task(output, sidecar, e)

    _finish_task(output, sidecar)


def cmd_resume(args):
    output = Path(args.output)
    try:
        sidecar = _read_sidecar(output)
    except FileNotFoundError as e:
        result_json(False, error=str(e))
        sys.exit(1)

    if sidecar.get("status") == "complete":
        print(f"Already complete: {output}", file=sys.stderr)
        result_json(True, path=str(output), cost_cents=0)
        return

    # Sidecars without the field had their submitted tasks recorded when they timed out.
    sidecar.setdefault("recorded_cents", _charged_cents(sidecar))
    kind = sidecar.get("kind")
    output.parent.mkdir(parents=True, exist_ok=True)

    try:
        if kind == "mesh":
            task_id = sidecar["image_to_model_task_id"]
            print(f"  resuming image_to_model: {task_id}", file=sys.stderr)
            result = poll_task(task_id)
            download_model(result, output)

        elif kind == "rig":
            stage = sidecar.get("stage")
            gen_id: str = sidecar["image_to_model_task_id"]

            if stage == "image_to_model":
                print(f"  resuming image_to_model: {gen_id}", file=sys.stderr)
                poll_task(gen_id)
                check_id = create_prerigcheck_task(gen_id)
                print(f"  animate_prerigcheck: {check_id}", file=sys.stderr)
                sidecar["prerigcheck_task_id"] = check_id
                sidecar["stage"] = "prerigcheck"
                _write_sidecar(output, sidecar)
                stage = "prerigcheck"

            if stage == "prerigcheck":
                check_id = sidecar["prerigcheck_task_id"]
                print(f"  resuming animate_prerigcheck: {check_id}", file=sys.stderr)
                check_result = poll_task(check_id)
                rt = check_result.get("output", {}).get("rig_type")
                if rt != "biped":
                    result_json(False, error=f"prerigcheck: rig_type={rt!r}; rig pipeline is biped-only",
                                cost_cents=_settle(output, sidecar))
                    sys.exit(1)
                rig_id = create_rig_task(gen_id, rig_type="biped")
                print(f"  animate_rig: {rig_id}", file=sys.stderr)
                sidecar["animate_rig_task_id"] = rig_id
                sidecar["stage"] = "animate_rig"
                _write_sidecar(output, sidecar)
                stage = "animate_rig"

            if stage == "animate_rig":
                rig_id = sidecar["animate_rig_task_id"]
                print(f"  resuming animate_rig: {rig_id}", file=sys.stderr)
                rig_result = poll_task(rig_id)
                download_model(rig_result, output)
            else:
                result_json(False, error=f"Unknown rig stage: {stage}")
                sys.exit(1)

        elif kind == "anim":
            task_id = sidecar["animate_retarget_task_id"]
            print(f"  resuming animate_retarget: {task_id}", file=sys.stderr)
            result = poll_task(task_id)
            download_model(result, output)

        else:
            result_json(False, error=f"Unknown sidecar kind: {kind!r}")
            sys.exit(1)

    except Exception as e:
        _fail_task(output, sidecar, e)

    _finish_task(output, sidecar)


def cmd_ledger(args):
    path = Path(args.ledger)
    if not path.exists():
        print(f"No ledger at {path}: nothing has been generated from this directory.", file=sys.stderr)
        sys.exit(1)
    records = ledger.read(path)
    print(ledger.render(records))
    try:
        budget = _budget_cents()
    except ValueError as e:
        print(f"WARNING: {e}", file=sys.stderr)
        return
    if budget is not None:
        spent = ledger.spent(records)
        print(f"Budget: {budget}¢ · spent {spent}¢ · left {max(budget - spent, 0)}¢")


def main():
    global _ARGS
    parser = argparse.ArgumentParser(description="Asset Generator — images (Gemini / xAI Grok) and GLBs (Tripo3D)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_img = sub.add_parser("image", help="Generate a PNG image (Gemini 5-15¢ or Grok 2¢)")
    p_img.add_argument("--prompt", required=True, help="Full image generation prompt")
    p_img.add_argument("--model", choices=["gemini", "grok"], default="grok",
                       help="Backend: grok (2¢, fast, simple images) or gemini (5-15¢, precise prompt following). Default: grok.")
    p_img.add_argument("--size", choices=ALL_SIZES, default="1K",
                       help="Resolution. Grok: 1K, 2K. Gemini: 512, 1K, 2K, 4K. Default: 1K.")
    p_img.add_argument("--aspect-ratio", choices=ALL_ASPECT_RATIOS, default="1:1",
                       help="Aspect ratio. Default: 1:1")
    p_img.add_argument("--image", default=None, help="Reference image for image-to-image edit")
    p_img.add_argument("-o", "--output", required=True, help="Output PNG path")
    p_img.set_defaults(func=cmd_image)

    p_vid = sub.add_parser("video", help="Generate MP4 video from prompt + reference image (5¢/sec)")
    p_vid.add_argument("--prompt", required=True, help="Video generation prompt")
    p_vid.add_argument("--image", required=True, help="Reference image path (starting frame)")
    p_vid.add_argument("--duration", type=int, required=True, help="Duration in seconds (1-15)")
    p_vid.add_argument("--resolution", choices=["480p", "720p"], default="720p",
                       help="Video resolution. Default: 720p")
    p_vid.add_argument("-o", "--output", required=True, help="Output MP4 path")
    p_vid.set_defaults(func=cmd_video)

    p_glb = sub.add_parser("glb", help="Convert PNG to static GLB (30¢ default, 60¢ hd)")
    p_glb.add_argument("--image", required=True, help="Input PNG path")
    p_glb.add_argument("--quality", default="default", choices=list(QUALITY_PRESETS.keys()),
                       help="default=30¢ v3.1 std (30k faces), hd=60¢ v3.1 detailed geom+HD texture")
    p_glb.add_argument("--no-pbr", dest="pbr", action="store_false", default=True,
                       help="Disable PBR (use if PBR output looks wrong)")
    p_glb.add_argument("--face-limit", type=int, default=30000,
                       help="Face cap for default quality, 10000-50000. Ignored when --quality hd. Default: 30000")
    p_glb.add_argument("-o", "--output", required=True, help="Output GLB path")
    p_glb.set_defaults(func=cmd_glb)

    p_rig = sub.add_parser("rig", help="Convert PNG to rigged biped GLB (preset cost + 25¢). Biped only.")
    p_rig.add_argument("--image", required=True, help="Input PNG path (biped character)")
    p_rig.add_argument("--quality", default="default", choices=list(QUALITY_PRESETS.keys()),
                       help="Underlying mesh preset (default or hd)")
    p_rig.add_argument("--no-pbr", dest="pbr", action="store_false", default=True,
                       help="Disable PBR")
    p_rig.add_argument("--face-limit", type=int, default=30000,
                       help="Face cap for default quality. Ignored when --quality hd. Default: 30000")
    p_rig.add_argument("-o", "--output", required=True, help="Output rigged GLB path")
    p_rig.set_defaults(func=cmd_rig)

    p_rt = sub.add_parser("retarget", help="Apply a preset:biped:* animation to a rigged GLB (10¢)")
    p_rt.add_argument("--rigged", required=True, help="Rigged GLB produced by `rig`")
    p_rt.add_argument("--animation", required=True, help="e.g. preset:biped:walk")
    p_rt.add_argument("-o", "--output", required=True, help="Output animated GLB path")
    p_rt.set_defaults(func=cmd_retarget)

    p_res = sub.add_parser("resume", help="Resume a timed-out Tripo3D job from its sidecar; never re-buys a finished step")
    p_res.add_argument("-o", "--output", required=True, help="Output path whose .tripo.json sidecar holds the pending task id(s)")
    p_res.set_defaults(func=cmd_resume)

    p_led = sub.add_parser("ledger", help="Print the sources table and total spend from the asset ledger (free)")
    p_led.add_argument("--ledger", default=str(ledger.LEDGER_PATH), help=f"Ledger file. Default: {ledger.LEDGER_PATH}")
    p_led.set_defaults(func=cmd_ledger)

    args = parser.parse_args()
    if args.command != "ledger":
        _ARGS = args
    args.func(args)


if __name__ == "__main__":
    main()
