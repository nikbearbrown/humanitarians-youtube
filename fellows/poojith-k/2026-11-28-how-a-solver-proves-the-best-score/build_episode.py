"""Episode-local orchestration. No shared toolkit source or indexes are written."""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess, sys, time, math, tempfile

SOURCE = Path(__file__).resolve().parent
TOOLKIT = Path.home() / "brutalist.art"
RUNTIME = Path(os.environ.get("HAI_VIDEO_RUNTIME",
                 str(Path(tempfile.gettempdir()) / "hai-video-max-flow-min-cut" / "work")))
CLASSES = [b+"_Diagram" for b in
           ["B01NETWORK","B02FLOW","B03CUT","B04PROOF","B05SOLVER","B06TAKEAWAY","B99CREDIT"]]

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def safe(s):
    result = str(s)
    roots = [(str(SOURCE), "<episode-source>"),
             (str(TOOLKIT), "<brutalist-toolkit>"),
             (str(RUNTIME), "<video-scratch>"),
             (str(Path.home()), "~")]
    for prefix, replacement in sorted(roots, key=lambda item: -len(item[0])):
        result = result.replace(prefix, replacement)
    # Preserve relative diagnostic names while redacting other absolute paths.
    pattern = r"(?<![\w/>:])(?:[A-Za-z]:[\\/]|/)[^\s\x27\x22<>]*"
    return re.sub(pattern, lambda match: "<local-path>/" +
                  re.split(r"[\\/]", match.group().rstrip(":,;"))[-1], result)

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


def run(argv, cwd, log):
    started=time.perf_counter()
    r=subprocess.run([str(x) for x in argv],cwd=cwd,capture_output=True,text=True)
    body=safe(r.stdout+"\n"+r.stderr)
    log.parent.mkdir(parents=True,exist_ok=True)
    log.write_text(body)
    print(log.name, "returncode",r.returncode,"elapsed_s",round(time.perf_counter()-started,3),flush=True)
    if r.returncode:
        print(body[-5000:],flush=True)
        raise RuntimeError("Canonical phase refused: "+log.name)
    return r

def prepare():
    if RUNTIME.exists():
        raise RuntimeError("Fresh runtime path already exists. Refusing to overwrite.")
    RUNTIME.mkdir(parents=True)
    for aspect in ["landscape","portrait"]:
        d=RUNTIME/aspect
        d.mkdir()
        for name in ["beat_sheet.json","scenes.py","FACTCHECK.md","SHOTLIST.md","PROMPTS.md","SOURCES.md","SCRIPT.md","example-output.json"]:
            shutil.copy2(SOURCE/name,d/name)
        if (SOURCE/"mp3").is_dir():
            shutil.copytree(SOURCE/"mp3",d/"mp3")
        else:
            (d/"mp3").mkdir()
        portrait_source=SOURCE/"beat_sheet.portrait.json"
        selected_sheet=portrait_source if aspect=="portrait" and portrait_source.is_file() else d/"beat_sheet.json"
        s=json.loads(selected_sheet.read_text())
        s["metadata"]["aspect_ratio"]="9:16" if aspect=="portrait" else "16:9"
        s["metadata"]["target_resolution"]={"width":2160,"height":3840} if aspect=="portrait" else {"width":3840,"height":2160}
        if aspect=="portrait":
            s["beats"][0]["shot"]["remotion"]["pattern"]="ClaudeComposerAsk916"
            s["beats"][0]["shot"]["remotion"]["props"]["segment"]="Proving the best score"
        (d/"beat_sheet.json").write_text(json.dumps(s,indent=2)+"\n")
    print("PREPARED neutral runtime",flush=True)

def gate(d):
    return run([sys.executable,TOOLKIT/"runtime/scripts/build_safety.py",d],d,d/"_qc/approval-gate.log")

def preflight(d):
    gate(d)
    for name in ["FACTCHECK.md","SHOTLIST.md","PROMPTS.md"]:
        if not (d/name).is_file() or not (d/name).read_text().strip():
            raise RuntimeError("Missing required source paperwork")
    for name in ["beat_lint.py","gate_shape.py"]:
        run([sys.executable,TOOLKIT/"runtime/qc"/name,d/"beat_sheet.json"],d,d/"_qc"/(name+".log"))
    for cls in CLASSES:
        run([sys.executable,TOOLKIT/"runtime/qc/static_scene_check.py",d/"scenes.py","--class",cls,"--quiet"],d,d/"_qc"/(cls+"-static.log"))
        run([sys.executable,TOOLKIT/"runtime/qc/wcag_margin_check.py",d/"scenes.py","--class",cls,"--quiet"],d,d/"_qc"/(cls+"-wcag.log"))

def render(d):
    gate(d)
    sys.path.insert(0,str(TOOLKIT/"runtime/scripts"))
    import remotion_scenes
    from build_safety import validate_project,validate_approvals,atomic_json
    s=json.loads((d/"beat_sheet.json").read_text())
    validate_project(s)
    validate_approvals(d,s)
    first=s["beats"][0]
    original_flags=remotion_scenes.browser_flags
    frames=math.ceil(float(first["actual_duration_s"])*24-1e-9)
    portrait=d.name=="portrait"
    remotion_scenes.browser_flags=lambda:native_browser_flags(original_flags(),["--fps=24",f"--duration={frames}","--timeout=120000","--width=1080" if portrait else "--width=1920","--height=1920" if portrait else "--height=1080"])
    try:
        msg=remotion_scenes.render_beat(d,first,False)
    finally:
        remotion_scenes.browser_flags=original_flags
    print(safe(msg),flush=True)
    if not msg.startswith("ok:"):
        raise RuntimeError("Canonical Remotion renderer did not fill the composer")
    remotion_scenes.stamp(first,d,time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()))
    atomic_json(d/"beat_sheet.json",s)
    # Deliberately omit shared consumers bookkeeping, never approval validation.
    res="2160,3840" if d.name=="portrait" else "3840,2160"
    (d/"manim").mkdir(exist_ok=True)
    for cls in CLASSES:
        bid=cls.split("_")[0]
        out=d/"manim"/(bid+".mp4")
        if out.exists():
            raise RuntimeError("Refusing to overwrite an existing visual")
        run([sys.executable,"-m","manim","-qk","--fps","24","-r",res,
             "--disable_caching","--media_dir",d/"manim-work","scenes.py",cls],
            d,d/"_qc"/(cls+"-render.log"))
        audit=[sys.executable,TOOLKIT/"runtime/qc/manim_layout_audit.py",d/"scenes.py",
               "--class",cls,"--png","--curve-strict"]
        if d.name=="portrait": audit.append("--portrait")
        run(audit,d,d/"_qc"/(cls+"-layout.log"))
        matches=list((d/"manim-work/videos").rglob(cls+".mp4"))
        if len(matches)!=1:
            raise RuntimeError("Scene output is ambiguous or absent")
        shutil.copy2(matches[0],out)
        if digest(matches[0])!=digest(out):
            raise RuntimeError("Scene copy digest mismatch")

def quiet_hold(d):
    target=d/"media/B98QUIET.mp4"
    if target.exists():
        raise RuntimeError("Refusing to overwrite quiet hold")
    frame=d/"_qc/takeaway-last.png"
    run(["ffmpeg","-v","error","-sseof","-0.05","-i",d/"manim/B06TAKEAWAY.mp4","-frames:v","1",frame],d,d/"_qc/quiet-frame.log")
    run(["ffmpeg","-v","error","-loop","1","-i",frame,"-frames:v","28","-r","24","-c:v","libx264","-crf","12","-pix_fmt","yuv420p",target],d,d/"_qc/quiet-hold.log")

def audio():
    d=RUNTIME/"landscape"
    gate(d)
    run([sys.executable,TOOLKIT/"runtime/scripts/generate_audio_kokoro.py",d],d,d/"_qc/audio.log")
    s=json.loads((d/"beat_sheet.json").read_text())
    q=RUNTIME/"portrait/beat_sheet.json"
    other=json.loads(q.read_text())
    for b in other["beats"]:
        measured=next(x for x in s["beats"] if x["beat_id"]==b["beat_id"])
        for key in ["actual_duration_s","audio_file"]:
            if key in measured:b[key]=measured[key]
        if b.get("audio_file"):
            dst=q.parent/b["audio_file"]
            if dst.exists():raise RuntimeError("Refusing to overwrite portrait audio")
            shutil.copy2(d/b["audio_file"],dst)
            if digest(d/b["audio_file"])!=digest(dst):raise RuntimeError("Audio copy mismatch")
    q.write_text(json.dumps(other,indent=2)+"\n")

def compile_final(d):
    gate(d)
    height="3840" if d.name=="portrait" else "2160"
    run([TOOLKIT/"art","final",d,"--height",height,"--fps","24","--out",d/"exports"],
        d,d/"_qc/final.log")

def main():
    global RUNTIME
    ap=argparse.ArgumentParser()
    ap.add_argument("--phase",choices=["prepare","audio","preflight","render","quiet","compile"],required=True)
    ap.add_argument("--aspect",choices=["landscape","portrait"],default="landscape")
    ap.add_argument("--runtime",type=Path,default=None,
                    help="Neutral video runtime path; keep generated media outside the source checkout.")
    a=ap.parse_args()
    if a.runtime is not None:
        RUNTIME = a.runtime.expanduser().resolve()
    os.environ.update({"HF_HUB_OFFLINE":"1","TRANSFORMERS_OFFLINE":"1",
                       "PYTHONDONTWRITEBYTECODE":"1","OMP_NUM_THREADS":"4"})
    os.environ["PATH"]=str(TOOLKIT/".venv/bin")+os.pathsep+os.environ["PATH"]
    os.sched_setaffinity(0,set(sorted(os.sched_getaffinity(0))[:4]))
    if a.phase=="prepare":prepare()
    elif a.phase=="audio":audio()
    elif a.phase=="quiet":quiet_hold(RUNTIME/a.aspect)
    elif a.phase=="preflight":preflight(RUNTIME/a.aspect)
    elif a.phase=="render":render(RUNTIME/a.aspect)
    elif a.phase=="compile":compile_final(RUNTIME/a.aspect)

if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        print("BUILD REFUSED:", safe(str(exc)), flush=True)
        raise SystemExit(2)
