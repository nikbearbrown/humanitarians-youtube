# FACTCHECK — YOLO: How AI Spots Every Object in Real Time

Status: Claude Code checked each claim against the sources below and the evidence run. Signed off by Likhith: I watched both the 16:9 and 9:16 cuts, went through each claim below against the linked sources, and I'm satisfied the video is accurate and looks good.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix / note |
|---|---|---|---|---|---|
| 1 | B02 | Boxes snap around every car, person and bike, thirty times a second | PASS (illustrative) | Real-time video is commonly 30 fps. YOLO runs at 45 fps (S1), so 30+ per second is supported | The street is a **drawing** with faceless silhouettes. The five boxes and confidences come from our run, not from a trained network. Label on screen: "drawn scene · boxes from our toy run" |
| 2 | B03 | Until 2015, R-CNN proposed about two thousand regions per image and checked each one | PASS | S2: R-CNN "generates around 2000 category-independent region proposals" (§1), selective search (§2.2). It runs a CNN on each warped region. S1 §3 also says "about 2000 from Selective Search" | On screen: "2,000 regions per image (about) · R-CNN · Girshick et al. · 2014". The 2,000 drawn regions are random rectangles, labelled "illustration" |
| 3 | B03 | Accurate, but too slow for live video | PASS | S1 §3: R-CNN takes "more than 40 seconds per image at test time" | No seconds figure shown on screen |
| 4 | B04 | In 2015, Joseph Redmon's team proposed YOLO: You Only Look Once. One network, one pass | PASS | S1: Redmon, Divvala, Girshick, Farhadi; arXiv v1 8 Jun 2015; published CVPR 2016 (S1b). The abstract describes a single network predicting boxes and classes in one evaluation | On screen: "2015 · CVPR 2016" |
| 5 | B05 | A 7 × 7 grid; each cell predicts boxes, a confidence and a class | PASS | S1 §2: S = 7, B = 2, C = 20 on Pascal VOC; each box carries x, y, w, h and a confidence; "Our final prediction is a 7×7×30 tensor." | 7 × 7 × 30 = 1,470 is computed in `evidence/yolo_toy.py`. Highlighted cells = the cells holding each drawn object's centre (our run) |
| 6 | B06 | Non-max suppression keeps the most confident box and drops overlapping boxes, measured by IoU | PASS | S1 §2.3 uses non-maximal suppression for multiple detections. IoU = overlap area ÷ union area | Our run: 21 toy detections → **5 kept, 16 dropped** at IoU > 0.5, same class. Worked pair: 13,062 ÷ 18,017 = **0.725** (shown 0.72). The car table shows our car's five candidates with their IoU against the kept box |
| 7 | B07 | The paper ran at 45 fps; a smaller version at about 155 | PASS | S1 abstract and Table 1: YOLO 45 fps, Fast YOLO 155 fps; §1: Titan X GPU | ms per frame (22.2 / 6.5 / 33.3 at 30 fps) computed in our run as 1000 ÷ fps |
| 8 | B08 | Small things packed close, like a flock of birds, get missed | PASS | S1 §2.4: "Our model struggles with small objects that appear in groups, such as flocks of birds." | Our run: 14 drawn birds land in 4 cells (4, 4, 3, 3). A v1 cell reports at most B = 2 boxes → **at most 8 of 14** findable. That is an upper bound from the bookkeeping, not a detector result |
| 9 | B08 | Later versions improved; YOLO now works in traffic cameras, drones, sports and factories | PASS (soft) | Later YOLO versions (v2 onward) added anchor boxes and multi-scale features aimed at small objects; YOLO-family detectors are widely used in traffic, drone, sports and industrial inspection systems | Kept general: no version numbers or benchmark scores on screen |
| 10 | B09 | In 2020, Redmon quit vision research over military uses and privacy | PASS | S3: Redmon tweeted on 20 Feb 2020 that he stopped computer-vision research. He wrote that "military applications and privacy concerns" became impossible to ignore (reported by Synced and The Batch) | On screen: "his public statement, February 2020". The tweet itself could not be fetched (X requires login); both reports quote it |
| 11 | B09 | The faster AI can see, the more it matters who's watching | EXEMPT | Closing line (framing, not a factual claim) | — |
| 12 | B10 | Viewer prompt: "Which cameras near me run object detection, and who gets the data?" | EXEMPT | Handoff prompt | — |

## Our run (every computed number on screen)

`evidence/yolo_toy.py` (numpy 2.5.3, seed 2015) reproduces YOLO v1's bookkeeping on a drawn 448 × 448 street (448 is the paper's input size). It is **not a trained network**: the 21 detections are jittered copies of the five drawn objects' boxes with seeded confidences, as neighbouring cells would propose them. NMS is greedy, per class, IoU threshold 0.5.

- grid: 7 × 7 × (2 × 5 + 20) = 1,470 numbers; responsible cells car (4,1), car (5,5), person (3,3), person (3,6), bike (3,1) (0-indexed row, col; shown 1-indexed on screen as "cell (5, 2)")
- NMS: 21 → 5 kept (one per object), 16 dropped; every dropped box overlapped its kept box at IoU 0.58 to 0.87
- worked IoU: boxes #0 and #1, overlap 13,062 px², union 18,017 px², IoU 0.725
- flock: 14 birds, 4 cells, at most 8 findable
- speed: 1000 ÷ 45 = 22.2 ms, 1000 ÷ 155 = 6.5 ms, 1000 ÷ 30 = 33.3 ms

Full log: `evidence/yolo_toy.out.txt`. This was the only run; nothing was tuned against its result.

## Sources

- S1 — Redmon, Divvala, Girshick, Farhadi, "You Only Look Once: Unified, Real-Time Object Detection", arXiv:1506.02640 (v1 8 Jun 2015). https://arxiv.org/abs/1506.02640 · full text https://arxiv.org/html/1506.02640v5
- S1b — the same paper at CVPR 2016. https://openaccess.thecvf.com/content_cvpr_2016/html/Redmon_You_Only_Look_CVPR_2016_paper.html
- S2 — Girshick, Donahue, Darrell, Malik, "Rich feature hierarchies for accurate object detection and semantic segmentation" (R-CNN), CVPR 2014. https://arxiv.org/abs/1311.2524 · https://arxiv.org/html/1311.2524v5
- S3 — Redmon's statement (Twitter, 20 Feb 2020), as reported by Synced, "YOLO Creator Says He Stopped CV Research Due to Ethical Concerns" (24 Feb 2020) https://syncedreview.com/2020/02/24/yolo-creator-says-he-stopped-cv-research-due-to-ethical-concerns/ and DeepLearning.AI's The Batch, "Code No Evil" https://www.deeplearning.ai/the-batch/code-no-evil · original tweet https://twitter.com/pjreddie/status/1230524770350817280
