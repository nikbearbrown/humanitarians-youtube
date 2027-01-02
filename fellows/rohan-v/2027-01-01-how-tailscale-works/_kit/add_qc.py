"""Gate V declarations for a week-13 reel's HyperFrames beats (B01-B06), in beat_sheet.json and vertical/beat_sheet.json.

contrast_regions: the dark three.js stage puts glows, particles and dim grid lines on screen; Gate V's whole-frame
test averages them with the text and reads "low contrast". These beats declare where their text lives (the title,
and the HUD column), and Gate V checks contrast there instead. The boxes follow hfkit.Frame's layout (title block;
HUD column x 0.615-0.935 W landscape, y 0.455-0.86 H phone) and were tested on frames of the rendered clips
(week-13/hfgate.py) before the finals.

    python add_qc.py <reel-dir>      # run after ./art vertical (which rewrites vertical/beat_sheet.json)
"""
import json
import sys
from pathlib import Path

reel = Path(sys.argv[1]).resolve()
REASON = ("Dark three.js stage: glows, particles and grid lines fill the frame by design; contrast is checked where "
          "the text is (title + HUD column), regions tested on the rendered clips.")
TITLE_L, TITLE_V = [0.06, 0.06, 0.6, 0.17], [0.06, 0.04, 0.95, 0.13]
HUD_L, HUD_V = [0.605, 0.2, 0.95, 0.84], [0.06, 0.45, 0.95, 0.87]
# sparse_by_design (phone): beats whose HUD numbers reveal on narration cues after Gate V's 50% sample; only the
# underfill / clustered checks are waived for them (Gate V's own rule). Each was measured on the rendered clip.
SPARSE_V = {
    "qr-codes-explainer": {"B05": "Phone: the logo beat's HUD column fills on its narration cues (13 x 13 stat from 'On my highest-level "
                                  "code', bars on 'thirteen' and 'four'); at Gate V's 50% sample only the stat is up (fill 48%); "
                                  "by 85% the column is full (fill 87%). Measured on the rendered clip."},
    "midi-explainer": {"B02": "Phone: the file beat's HUD column fills on its narration cues (byte count on 'eight-bar tune', the "
                              "MIDI vs CD bars on 'CD-quality', the ratio on 'times'); at Gate V's 50% sample only the count is up "
                              "(fill 46%); by 85% the column is full (fill 74%). Measured on the rendered clip."},
    "passwords-explainer": {"B06": "Phone: the lessons beat's HUD column fills on its narration cues (LinkedIn card on "
                                   "'LinkedIn', length panel on 'length', guidance card on 'fifteen'); at Gate V's 50% "
                                   "sample only the first card is up (fill 55%); by 85% the column is full (fill 84%). "
                                   "Measured on the rendered clip."},
    "green-screens-explainer": {
        "B04": "Phone: the spill beat is a close-up of one shirt edge (the tint is the subject), with the 24-levels stat "
               "below; at Gate V's 50% sample the fix card is not up yet (fill 53%); it appears on 'The fix'. By design.",
        "B07": "Phone: the apply card's three steps were shortened to one line each so no step wraps; the card is "
               "shorter than the safe area (fill 53% at 50%). By design: the type is at the phone scale."},
    "we-will-be-progress": {
        "B07": "Phone: the apply card's three steps were shortened to one line each so no step wraps; the card is "
               "shorter than the safe area. By design: the type is at the phone scale."},
}
SPARSE_V.update({
    "touchscreens-explainer": {"B04": "Phone: the position beat's HUD column fills on its narration cues (the 5,000-touches count on 'five thousand', "
        "the error panel on 'nearest'); at Gate V's 50% sample only the 4.1 mm card is up (fill 54%); by 85% the column is full (fill 84%). "
        "Measured on the rendered clip."},
    "zip-files-explainer": {"B06": "Phone: the limit beat's second panel comes in on 'eight files'; at Gate V's 50% sample only the +243 count is up "
        "(fill 52%); by 85% the column is full (fill 81%). Measured on the rendered clip."},
})
# Week 17: at the 50% sample these HUD columns hold one glass panel, and its translucent fill counts as ink in the whole-column
# box, which pulls the average down. The box sits inside the panel instead, so the text is measured against the panel it is on.
# zip B02's box is the panel's heading: its two rows are dim placeholders until their numbers are spoken (whole column clean at 85/97%).
# Week 18: same reason. One box per panel that is up at both samples; every panel was also measured on its own (panelboxes.py), all clean.
SPARSE_V.update({
    "agent-scoring-explainer": {
        "B03": "Phone: the second number (99 of 289) comes in on 'ninety-nine'; at Gate V's 50% sample only the first is up (fill 54%, the "
               "minimum is 55%); by 85% both are up. Measured on the rendered clip.",
        "B05": "Phone: the third number (18%) comes in on 'all ten work'; at Gate V's 50% sample it is not up yet (fill 54%, the minimum is "
               "55%); by 85% all three are up. Measured on the rendered clip."},
    "prompt-injection-explainer": {"B06": "Phone: the last panel (emails I asked for) comes in on 'all hundred and fifteen'; at Gate V's 50% "
        "sample it is not up yet (fill 54%, the minimum is 55%); by 85% it is up. Measured on the rendered clip."},
})
# Week 19: same reason, same way (panelboxes.py). Where a beat opens with a big number and no panel, the box is that number and its label.
SPARSE_V.update({
    "tailscale-explainer": {
        "B04": "Phone: the three chances come in on 'about half' and 'after a thousand'; at Gate V's 50% sample only the 256 is up (fill 51%, the "
               "minimum is 55%); by 85% all are up (fill 83%). Measured on the rendered clip.",
        "B05": "Phone: what the relay sees and what the computer reads come in on their own words; at Gate V's 50% sample only the first panel is "
               "up (fill 55%, just under the minimum); by 85% all three are up (fill 84%). Measured on the rendered clip.",
        "B06": "Phone: the two measured machines come in on 'on my own network'; at Gate V's 50% sample only the 90 is up (fill 53%, the minimum is "
               "55%); by 85% both are up (fill 81%). Measured on the rendered clip."},
})
HUD_BOX = {
    ("ai-watermark-explainer", "l", "B01"): [[0.621, 0.2215, 0.929, 0.3178], [0.621, 0.3812, 0.929, 0.6447]],
    ("ai-watermark-explainer", "l", "B02"): [[0.621, 0.2215, 0.929, 0.3558]],
    ("ai-watermark-explainer", "l", "B03"): [[0.621, 0.2215, 0.929, 0.4049]],
    ("ai-watermark-explainer", "l", "B04"): [[0.621, 0.2215, 0.929, 0.4276]],
    ("ai-watermark-explainer", "l", "B05"): [[0.621, 0.2215, 0.929, 0.5604]],
    ("ai-watermark-explainer", "l", "B06"): [[0.621, 0.2215, 0.929, 0.5433]],
    ("ai-watermark-explainer", "v", "B01"): [[0.073, 0.477, 0.927, 0.5655], [0.073, 0.5939, 0.927, 0.8379]],
    ("ai-watermark-explainer", "v", "B02"): [[0.073, 0.4754, 0.927, 0.5988]],
    ("ai-watermark-explainer", "v", "B03"): [[0.073, 0.4785, 0.927, 0.6324]],
    ("ai-watermark-explainer", "v", "B04"): [[0.073, 0.4931, 0.927, 0.6835]],
    ("ai-watermark-explainer", "v", "B05"): [[0.073, 0.5007, 0.927, 0.8142]],
    ("ai-watermark-explainer", "v", "B06"): [[0.073, 0.4718, 0.927, 0.7314]],
    ("tailscale-explainer", "l", "B01"): [[0.621, 0.2215, 0.929, 0.3211]],
    ("tailscale-explainer", "l", "B02"): [[0.621, 0.2215, 0.929, 0.3197], [0.621, 0.3831, 0.929, 0.4813]],
    ("tailscale-explainer", "l", "B03"): [[0.621, 0.3951, 0.929, 0.5294]],
    ("tailscale-explainer", "l", "B04"): [[0.605, 0.2, 0.945, 0.36]],
    ("tailscale-explainer", "l", "B05"): [[0.621, 0.2215, 0.929, 0.3239]],
    ("tailscale-explainer", "v", "B01"): [[0.073, 0.5087, 0.927, 0.5999]],
    ("tailscale-explainer", "v", "B02"): [[0.073, 0.4843, 0.927, 0.5741], [0.073, 0.6098, 0.927, 0.6996]],
    ("tailscale-explainer", "v", "B03"): [[0.073, 0.5853, 0.927, 0.7087]],
    ("tailscale-explainer", "v", "B04"): [[0.06, 0.46, 0.94, 0.58]],
    ("tailscale-explainer", "v", "B05"): [[0.073, 0.4806, 0.927, 0.5618]],
    ("tailscale-explainer", "v", "B06"): [[0.06, 0.46, 0.94, 0.62]],
    ("prompt-injection-explainer", "l", "B02"): [[0.621, 0.2215, 0.929, 0.3164], [0.621, 0.3799, 0.929, 0.5109]],
    ("prompt-injection-explainer", "l", "B03"): [[0.621, 0.4058, 0.929, 0.7192]],
    ("prompt-injection-explainer", "l", "B04"): [[0.621, 0.2215, 0.929, 0.3526], [0.621, 0.416, 0.929, 0.6039]],
    ("prompt-injection-explainer", "l", "B05"): [[0.621, 0.4058, 0.929, 0.5623]],
    ("prompt-injection-explainer", "l", "B06"): [[0.621, 0.2215, 0.929, 0.3164]],
    ("prompt-injection-explainer", "v", "B01"): [[0.073, 0.5033, 0.927, 0.6717]],
    ("prompt-injection-explainer", "v", "B02"): [[0.073, 0.5186, 0.927, 0.6056], [0.073, 0.6757, 0.927, 0.7962]],
    ("prompt-injection-explainer", "v", "B04"): [[0.073, 0.4897, 0.927, 0.6105], [0.073, 0.6517, 0.927, 0.8251]],
    ("prompt-injection-explainer", "v", "B06"): [[0.073, 0.4728, 0.927, 0.5585]],
    ("agent-scoring-explainer", "v", "B01"): [[0.073, 0.4744, 0.927, 0.5949]],
    ("agent-scoring-explainer", "v", "B02"): [[0.073, 0.4772, 0.927, 0.6418]],
    ("agent-scoring-explainer", "v", "B04"): [[0.073, 0.479, 0.927, 0.6493]],
    ("agent-scoring-explainer", "v", "B05"): [[0.073, 0.4944, 0.927, 0.5582]],
    ("touchscreens-explainer", "v", "B01"): [0.085, 0.485, 0.915, 0.605],
    ("touchscreens-explainer", "v", "B04"): [0.085, 0.482, 0.915, 0.553],
    ("touchscreens-explainer", "v", "B05"): [0.085, 0.495, 0.915, 0.632],
    ("zip-files-explainer", "l", "B02"): [0.622, 0.226, 0.928, 0.268],
    ("zip-files-explainer", "v", "B02"): [0.085, 0.512, 0.915, 0.548],
}
for sheet, vertical in ((reel / "beat_sheet.json", False), (reel / "vertical" / "beat_sheet.json", True)):
    if not sheet.exists():
        continue
    s = json.loads(sheet.read_text(encoding="utf-8"))
    for b in s["beats"]:
        why_any = SPARSE_V.get(s["metadata"]["slug"].replace("-vertical", ""), {}).get(b["beat_id"]) if vertical else None
        if b["shot"].get("source") != "hyperframes":
            if why_any:      # a Remotion card (B07) declared sparse on the phone
                qc = b.setdefault("qc", {})
                qc["sparse_by_design"] = True
                qc["sparse_reason"] = why_any
            continue
        qc = b.setdefault("qc", {})
        box = HUD_BOX.get((s["metadata"]["slug"].replace("-vertical", ""), "v" if vertical else "l", b["beat_id"]), HUD_V if vertical else HUD_L)
        qc["contrast_regions"] = [{"label": "title", "box": TITLE_V if vertical else TITLE_L}] + [
            {"label": "hud" if k == 0 else f"hud {k + 1}", "box": x} for k, x in enumerate(box if isinstance(box[0], list) else [box])]
        qc["contrast_reason"] = REASON
        why = SPARSE_V.get(s["metadata"]["slug"].replace("-vertical", ""), {}).get(b["beat_id"]) if vertical else None
        if why:
            qc["sparse_by_design"] = True
            qc["sparse_reason"] = why
    sheet.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    print("qc declarations written:", sheet.relative_to(reel))
