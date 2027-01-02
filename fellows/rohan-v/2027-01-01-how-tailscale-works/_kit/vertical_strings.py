"""Shortened on-screen strings for the 9:16 cut's Remotion apply card (vertical/beat_sheet.json, B07), so phone
text fits on one line at the phone type scale. Narration is identical in both cuts; each short form says the same
thing. Run after ./art vertical:   python vertical_strings.py <reel-dir>"""
import json
import sys
from pathlib import Path

reel = Path(sys.argv[1]).resolve()
SHORT = {
    "green-screens-explainer": {"B07": {
        "title": "Shoot Your Own", "lede": "Even light, distance, no green.", "phoneType": True,
        "steps": ["Light it evenly", "Stand well back", "Don't wear green"], "sparkScale": 1.25,
        "sparkLine": "Even light beats clever software."}},
    "we-will-be-progress": {"B07": {
        "title": "Make a Lyric Video", "lede": "Lyrics that land.", "phoneType": True,
        "steps": ["Time every word", "Check the flags", "Ask native speakers"], "sparkScale": 1.25,
        "sparkLine": "Every word, timed."}},
    "qr-codes-explainer": {"B07": {
        "title": "Make a Good QR Code", "lede": "A border and spare bytes.", "phoneType": True,
        "steps": ["Leave a blank border", "Higher level for logos", "Short link, small code"], "sparkScale": 1.25,
        "sparkLine": "Spare bytes fix small damage."}},
    "midi-explainer": {"B07": {
        "title": "Try MIDI Yourself", "lede": "Notes you can edit.", "phoneType": True,
        "steps": ["Open a free music app", "Play a few notes", "Change the instrument"], "sparkScale": 1.25,
        "sparkLine": "The notes stay; the sound changes."}},
    "passwords-explainer": {"B07": {
        "title": "Protect Your Passwords", "lede": "Long, unique, two steps.", "phoneType": True,
        "steps": ["Passphrase or a manager", "Never reuse one", "Turn on two-step login"], "sparkScale": 1.25,
        "sparkLine": "Length beats clever symbols."}},
    "vinyl-explainer": {"B07": {
        "title": "Best From Vinyl", "lede": "A wiggle, a curve, a needle.", "phoneType": True,
        "steps": ["Keep the grooves clean", "Use a phono stage", "Inner tracks: less detail"], "sparkScale": 1.25,
        "sparkLine": "The curve goes down, then up."}},
    "touchscreens-explainer": {"B07": {
        "title": "If It Ignores You", "lede": "Give it a conductor.", "phoneType": True,
        "steps": ["Dry the glass", "Conductive-tip gloves", "Not a plastic pen"], "sparkScale": 1.25,
        "sparkLine": "It senses conductors, not pressure."}},
    "zip-files-explainer": {"B07": {
        "title": "When to Zip", "lede": "Text yes, photos no.", "phoneType": True,
        "steps": ["Zip text and tables", "Skip photos and video", "Zip a folder to send"], "sparkScale": 1.25,
        "sparkLine": "Zip what repeats."}},
    "prompt-injection-explainer": {"B07": {
        "title": "Using It Safely", "lede": "", "phoneType": True,
        "steps": ["Give it little access", "Make it ask first", "Beware strangers' text"], "sparkScale": 1.25,
        "sparkLine": "Limit what it can do."}},
    "agent-scoring-explainer": {"B07": {
        "title": "Testing an Agent", "lede": "", "phoneType": True,
        "steps": ["Check the result", "Accept any safe route", "Run it many times"], "sparkScale": 1.25,
        "sparkLine": "Judge the result, then repeat."}},
    "tailscale-explainer": {"B07": {
        "title": "Reach Your Devices", "lede": "", "phoneType": True,
        "steps": ["Install it on each one", "Use the same account", "Use two-step login"], "sparkScale": 1.25,
        "sparkLine": "One account opens them all."}},
    "ai-watermark-explainer": {"B07": {
        "title": "Reading a Result", "lede": "", "phoneType": True,
        "steps": ["Found: good evidence", "Not found: no proof", "One test isn't enough"], "sparkScale": 1.25,
        "sparkLine": "No mark doesn't mean no AI."}},
}
p = reel / "vertical" / "beat_sheet.json"
b = json.loads(p.read_text(encoding="utf-8"))
slug = b["metadata"]["slug"].replace("-vertical", "")
for x in b["beats"]:
    if x["beat_id"] in SHORT.get(slug, {}):
        x["shot"]["remotion"]["props"].update(SHORT[slug][x["beat_id"]])
p.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("vertical strings set for", slug)
