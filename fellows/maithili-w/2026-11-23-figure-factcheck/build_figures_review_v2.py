"""Build a self-contained reviewer workbook (Chapter_N_figures_review_v2.xlsx).

Usage:
    python build_figures_review_v2.py Chapter1/Chapter_1_figures_data.json

Sheets: Summary, Review (one row per figure, its issues and evidence numbered inside the row)
and Chapter Notes. All content comes from the JSON; the workbook is written next to it.
Thumbnail, table and dropdown helpers are imported from build_figures_workbook.py, which this
script does not modify. Requires openpyxl and Pillow.

The workbook is meant to be read on its own, so no cell names the working files (blind
descriptions, inventory, report) or internal claim IDs. Those are used here only to decide:

* Where an issue is ([Image], [Caption], [Image vs. caption]). The JSON has no such field, so it
  is inferred: an issue that mentions the caption and also the image/drawing/labels is
  "Image vs. caption"; one that mentions only the caption, or comes from the caption inventory,
  is "Caption"; everything else is "Image".
* Which issues rest on a source claim. An issue is linked to a claim when its description or
  evidence cites the claim by ID ("claim B5", "claims C1–C4"); only Contradicted and Not found
  claims are linked this way. A Contradicted or Not found claim that no issue cites is added to
  the Evidence column as an extra numbered item.
* Which issues get an Evidence entry: those linked to a Contradicted or Not found claim, plus any
  whose evidence cites an outside source (a link, PMID, NCBI book or NCI page). For the latter,
  the claim of any verdict that shares that source and overlaps the issue's wording most supplies
  the passage; if none does, the entry gives the issue and the cited source.
"""
import datetime
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image as PILImage
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, OneCellAnchor
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.styles import Alignment, Font
from openpyxl.utils import column_index_from_string
from openpyxl.utils.units import pixels_to_EMU

from build_figures_workbook import (
    BODY_FONT, BOLD_FONT, FONT, HEADER_FILL, HEADER_FONT, IMAGE_COL_WIDTH, ISSUE_TYPES, MAX_ROW_PT,
    PX_TO_PT, TITLE_FONT, URGENCY_STYLES, VERDICTS, WRAP, add_dropdown, col_of, color_urgency,
    make_thumbnail, write_table,
)

EVIDENCE_VERDICTS = ("Contradicted", "Not found")
ALLOWED_SOURCES = "cancer.gov, NCBI, PubMed reviews"
LINE_PT = 15        # height of one wrapped line of 11 pt Arial
ROW_PAD_PT = 6
GAP_PX = 6          # space between stacked thumbnails

REVIEW_HEADERS = ["Figure", "Image", "Full-size Image", "Location", "Caption", "Verdict",
                  "Why it needs review", "Urgency", "Issues to review", "Evidence",
                  "Reviewer Agrees with Verdict", "Reviewer Urgency", "False Positives (issue numbers)",
                  "Missed Issues", "Reviewer Comments"]
REVIEWER_COLS = REVIEW_HEADERS[-5:]
REVIEW_WIDTHS = [9, IMAGE_COL_WIDTH, 18, 30, 55, 13, 30, 10, 60, 70, 14, 12, 14, 35, 35]

IMAGE, CAPTION, BOTH = "Image", "Caption", "Image vs. caption"


# ---------- claim references (used internally, never printed) ----------

ID_LIST = r"[A-Z]\d+[a-z]?(?:\s*(?:[–-]|,|and|&)\s*[A-Z]?\d+[a-z]?)*"


def _id_parts(token):
    """'F12a' -> ('F', 12, 12, 'a'); 'F1–F2' -> ('F', 1, 2, ''); 'C1–4' -> ('C', 1, 4, '')."""
    m = re.fullmatch(r"([A-Z])(\d+)([a-z]?)(?:\s*[–-]\s*([A-Z])?(\d+)([a-z]?))?", token.strip())
    if not m:
        return None
    letter, lo, suffix = m.group(1), int(m.group(2)), m.group(3)
    hi = int(m.group(5)) if m.group(5) else lo
    return letter, lo, hi, suffix if not m.group(5) else ""


def _claims_in(group, claims):
    """Claims whose IDs fall within an ID list such as 'B5', 'C1–C4' or 'D1, D3'."""
    refs, letter = [], group[0]
    for piece in re.split(r"\s*(?:,|\band\b|&)\s*", group):
        if piece and not piece[0].isupper():
            piece = letter + piece
        parts = _id_parts(piece)
        if parts:
            refs.append(parts)
    hits = []
    for c in claims:
        cp = _id_parts(c["id"])
        if cp and any(r[0] == cp[0] and r[1] <= cp[2] and cp[1] <= r[2] and (not r[3] or r[3] == cp[3])
                      for r in refs):
            hits.append(c)
    return hits


def cited_claims(text, claims, fig_no=None):
    """Claims that `text` cites by ID after the word 'claim'/'claims', or as a row of the figure's own
    fact-check table ('14.2.5 Fact-check row 1c', 'Fact-check rows 15, 18, 19'). A row cited for
    another figure ('14.5.1 Fact-check row 3' in a 14.2.5 issue) is not this figure's claim."""
    hits = []
    for m in re.finditer(r"\bclaims?\s+(" + ID_LIST + ")", text):
        found = _claims_in(m.group(1), claims)
        if not found:
            # 'claim C2' naming the caption-row label a claim's text starts with ('C2 This sample…',
            # 'C3: N ranges…', 'Image: N1 = …'). A label that starts several claims is left to
            # shared_label_claims(), which gives each of them to one citing issue.
            for label in _cited_labels(m.group(1)):
                cands = _labelled_claims(label, claims)
                if len(cands) > 1:
                    cands = []
                if not cands:
                    cands = _nth_description_claim(label, claims)
                found += [c for c in cands if c not in found]
        hits += [c for c in found if c not in hits]
    for seg in text.split(";"):
        for m in re.finditer(r"(?:(?i:fact-check)(?:,\s*\w+)?(?:\s+rows?)?|\bdescription items?)\s+(?:#?(" + ROW_LIST +
                             r")\b|'([^']+)')", seg):
            figs = re.findall(r"\b\d+\.\d+\.\d+\b", seg[:m.start()])
            if figs and fig_no and figs[-1] != fig_no:
                continue
            if m.group(1):
                hits += [c for c in _claims_for_ids(m.group(1), claims) if c not in hits]
            else:  # cited by wording: "fact-check row 'Green = AKT-high'"
                want = _tokens(m.group(2))
                hits += [c for c in claims if want and want <= _tokens(claim_words(c)) and c not in hits]
        for m in re.finditer(r"\bclaim\s+'(.+?)'(?=\s*(?:\(|;|$))", seg):  # "5.2.2 claim 'Retroviruses cause …' (Contradicted)"
            figs = re.findall(r"\b\d+\.\d+\.\d+\b", seg[:m.start()])
            if figs and fig_no and figs[-1] != fig_no:
                continue
            want = _tokens(m.group(1))
            hits += [c for c in claims if want and want <= _tokens(claim_words(c)) and c not in hits]
    return hits


# Some chapters (19) cite the fact-check by report section and row label: "Figure 19.2.1 A (C1 Conflicting),
# B (C6 Not found)", and write those labels bare in the issue text: "(C2 Not shown)", "(C15, not shown …)".
# Section A is the caption comparison, section B the fact-check table. Only issues whose evidence uses that
# citation form are handled here, so chapters that write IDs differently are unaffected.
_SECTION_GROUP = r"((?:[A-D](?:\s*\((?:[^()]|\([^()]*\))*\))?(?:,\s*|\s+and\s+)?)+)"


def cites_report_sections(evidence, fig_no):
    return re.search(r"\bFigure " + re.escape(fig_no) + r"\s+[A-D](?=[\s(,;]|$)", evidence) is not None


def _label_claims(label, claims):
    """Claims a bare row label names: 'C14' -> C14 or C14a, C14b, …"""
    return [c for c in claims if re.fullmatch(re.escape(label) + r"[a-z]?", _norm_id(c["id"]), re.I)]


def report_section_claims(evidence, fig_no, claims):
    """Claims named in the fact-check section of 'Figure 19.3.4 B (C1, C11, C15 Not found)'."""
    hits = []
    for m in re.finditer(r"\bFigure " + re.escape(fig_no) + r"\s+" + _SECTION_GROUP, evidence):
        for b in re.finditer(r"\bB\s*\(((?:[^()]|\([^()]*\))*)\)", m.group(1)):
            for label in re.findall(r"(?<![\w.])([CD]\d+)(?![\d.])", b.group(1)):
                hits += [c for c in _label_claims(label, claims) if c not in hits]
    return hits


_BARE_STATUS = r"(?:\s+(?:is\s+)?(?:Not found|Not shown|Conflicting|Contradicted|Supported|Shown)(?:[^()]|\([^()]*\))*)?"


def strip_bare_labels(text, claims):
    """Remove bare row labels: '(C1)' and '(C2 Not shown)' go; '(C15, not shown …)' keeps its words;
    'sectioning (C10):' loses the aside; a label left in running text becomes its claim's words."""
    text = re.sub(r"\s*\([CD]\d+[a-z]?" + _BARE_STATUS + r"\)", "", text)
    text = re.sub(r"\(([CD]\d+[a-z]?),\s+", "(", text)

    def words(m):
        hits = [c for c in claims if _norm_id(c["id"]) == m.group(1).lower()] or _label_claims(m.group(1), claims)
        if len(hits) != 1:
            return m.group(0)
        w = claim_words(hits[0])
        return f"'{w}'" if '"' in w else f'"{w}"'

    return re.sub(r"(?<![\w.–-])([CD]\d+[a-z]?)(?![\w.–-])", words, text)


def _cites_fact_check_only(evidence, fig_no):
    """True when the evidence cites this figure's fact-check but names no row, ID or wording, including
    the bare form 'Chapter_4_figures_report.md, 4.2.1 (Not found)'."""
    if re.search(r"_figures_report\.md,\s*(?:Figure\s+)?" + re.escape(fig_no) + r"\s*(?:\([^)]*\)\s*)?(?:;|$)", evidence):
        return True
    for m in re.finditer(re.escape(fig_no) + r"\s+(?i:fact-check)\b(?!\s+(?:rows?\s+)?#?[A-Za-z]?\d)(?!\s*,?\s*\w*\s*rows?\s+')", evidence):
        return True
    return False


def quoted_claims(text, claims):
    """When an issue cites a fact-check row or a claim by wording ("image claim 'Adapted from CDC'"),
    a claim it quotes word for word is the claim it rests on, even if the row or wording it cites
    points elsewhere or is abbreviated."""
    if not re.search(r"(?i:fact-check)(?:,\s*\w+)?\s+rows?\b|\bdescription items?\b|\bclaims?\s+'", text):
        return []
    quoted = {q.lower().strip(" .") for q in re.findall(r"'([^']{12,})'|\"([^\"]{12,})\"", text) for q in q if q}
    return [c for c in claims if claim_words(c).lower().strip(" .'\"") in quoted]


def _cited_labels(group):
    return {p.strip() for p in re.split(r"\s*(?:,|\band\b|&)\s*", group)}


def _labelled_claims(label, claims):
    """Claims whose text starts with `label`: 'C2 This…', 'C3: N ranges…', 'C2/C3 …', 'Image: N1 = …'."""
    out = []
    for c in claims:
        lead = re.match(r"(?:Image:\s*)?([A-Z]\d+[a-z]?(?:\s*/\s*[A-Z]?\d+[a-z]?)*)(?::\s*|\s+(?=[A-Za-z'\"(…=]))", c["claim"])
        if lead and label in {x.strip() for x in lead.group(1).split("/")}:
            out.append(c)
    return out


def shared_label_claims(issues_text, claims):
    """For labels several claims share ('claim C3' when two claims start 'C3:'): {claim index: issue index}.
    Each such claim goes to the citing issue whose wording it matches best; a tie goes to the first."""
    citing = {}
    for k, text in enumerate(issues_text):
        for m in re.finditer(r"\bclaims?\s+(" + ID_LIST + ")", text):
            if _claims_in(m.group(1), claims):
                continue
            for label in _cited_labels(m.group(1)):
                cands = _labelled_claims(label, claims)
                if len(cands) > 1:
                    for c in cands:
                        citing.setdefault(claims.index(c), []).append(k)
    out = {}
    for ci, ks in citing.items():
        cw = _words(claim_words(claims[ci]))
        out[ci] = max(dict.fromkeys(ks), key=lambda k: (len(cw & _words(issues_text[k])), -k))
    return out


def _nth_description_claim(label, claims):
    """'D2' -> the second claim written 'D: …', for figures whose image claims carry no number."""
    m = re.fullmatch(r"D(\d+)", label)
    plain_d = [c for c in claims if re.match(r"D:\s", c["claim"])]
    if not m or any(_norm_id(c["id"]) == label.lower() for c in claims):
        return []
    n = int(m.group(1))
    return [plain_d[n - 1]] if 0 < n <= len(plain_d) else []


_LABEL_ITEM = r"[CD]\d+[a-z]?(?:\s*[–-]\s*[CD]?\d+[a-z]?)?\s+(?:Not found|Contradicted|Supported)(?:\s*\([^()]*\))?"
_LABEL_ASIDE = re.compile(r"\s*\((" + _LABEL_ITEM + r"(?:\s*,\s*" + _LABEL_ITEM + r")*)\)")


def _aside_claims(aside, claims):
    """The claims an aside like 'D1–D3 Not found' names by their text labels; None unless every
    label belongs to a claim of the figure."""
    found = []
    for lab in re.findall(r"([CD]\d+[a-z]?(?:\s*[–-]\s*[CD]?\d+[a-z]?)?)\s+(?:Not|Contra|Supp)", aside):
        m = re.fullmatch(r"([CD])(\d+)\s*[–-]\s*[CD]?(\d+)", lab)
        labels = [f"{m.group(1)}{i}" for i in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [lab]
        for label in labels:
            hits = _claims_with_label(label, claims)
            if not hits:
                return None
            found += [c for c in hits if c not in found]
    return found


def label_aside_claims(text, claims):
    """Claims named by label asides in an issue's text."""
    out = []
    for m in _LABEL_ASIDE.finditer(text):
        out += [c for c in (_aside_claims(m.group(1), claims) or []) if c not in out]
    return out


def drop_label_asides(text, claims):
    """Remove label asides whose labels all belong to the figure's claims, as '(claim B5 …)' is removed."""
    return _LABEL_ASIDE.sub(lambda m: "" if _aside_claims(m.group(1), claims) is not None else m.group(0), text)


def _tokens(text):
    return set(re.findall(r"[\w+=-]+", text.lower()))


# Row IDs as some chapters number their claims: 6, 1a, d5, 4–5, "15, 18, 19".
ROW_ID = r"[a-zA-Z]?\d+[a-z]?"
ROW_ID_RANGE = ROW_ID + r"(?:\s*–\s*[A-Za-z]?\d+[a-z]?)?"  # also C1–C2, a claim ID in some chapters
_PAREN = r"(?:\s*\((?:[^()]|\([^()]*\))*\))?"
_LIST_ITEM = ROW_ID_RANGE + r"(?:/" + ROW_ID_RANGE + r")*"
ROW_LIST = _LIST_ITEM + r"(?:" + _PAREN + r"\s*(?:[–-]|,|\band\b)\s*#?" + _LIST_ITEM + r")*"


def _norm_id(cid):
    """'C2 (term)' -> 'c2'; IDs compare without case."""
    return re.sub(r"\s*\(.*\)$", "", cid).strip().lower()


def _claims_for_ids(group, claims):
    """Claims named by a cited ID list. An ID is matched whole first ('C1–C4, C9', 'C6/C7' and
    'C1–C2' can each be one claim's ID); only otherwise is it split into its parts and ranges."""
    by_id = {}
    for c in claims:
        by_id.setdefault(_norm_id(c["id"]), []).append(c)
    group = re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)", "", group).strip()  # drop '(Not found)' etc.
    if group.lower() in by_id:
        return by_id[group.lower()]
    hits = []
    for piece in re.split(r"\s*(?:,|\band\b)\s*", group):
        piece = piece.lstrip("#").lower()
        if piece in by_id:
            hits += by_id[piece]
            continue
        before = len(hits)
        for sub in piece.split("/"):
            wanted = {i.lower() for i in _row_ids(sub)}  # 'row D2' is claim d2
            hits += [c for c in claims if _norm_id(c["id"]) in wanted and c not in hits]
        if len(hits) == before:  # no such ID: the label the claim's text starts with ('D1 Pale-green …')
            hits += [c for c in _claims_with_label(piece, claims) if c not in hits]
    return hits


def _text_label(c):
    """The row label a claim's text starts with: 'C1/C2 Blue = …' -> 'C1/C2'; None if it has none."""
    m = re.match(r"([CD]\d+[a-z]?(?:\s*[/–]\s*[CD]?\d+[a-z]?)*)(?::\s*|\s+)", c["claim"])
    return re.sub(r"\s+", "", m.group(1)) if m else None


def _claims_with_label(label, claims):
    """Claims whose text label is `label` ('C5b', 'D1', 'C1/C2'), compared without case."""
    label = re.sub(r"\s+", "", label).lower()
    return [c for c in claims if (_text_label(c) or "").lower() == label]


def _row_ids(group):
    ids = set()
    for piece in re.split(r"\s*(?:,|\band\b)\s*", group.strip()):
        piece = piece.lstrip("#")
        ids.add(piece)
        m = re.fullmatch(r"([a-zA-Z]?)(\d+)\s*[–-]\s*\1?(\d+)", piece)  # 4–5, d1–d2
        if m:
            ids |= {m.group(1) + str(i) for i in range(int(m.group(2)), int(m.group(3)) + 1)}
    return ids


def verdict(c):
    """The claim's verdict without markdown bold ('**Contradicted** (outdated)' -> 'Contradicted (outdated)')."""
    return c["verdict"].replace("**", "").strip()


def needs_evidence(c):
    """Contradicted or Not found, including qualified ('Not found (as worded)', 'Contradicted (in
    part)') and mixed verdicts ('Supported (simplified) (PDGFRβ); Not found (CD29)')."""
    return any(part.strip().startswith(EVIDENCE_VERDICTS) for part in verdict(c).split(";"))


# ---------- plain-word text ----------

def plain(text):
    """Drop markdown bold and turn [text](url) links into 'text (url)'."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", text).strip()


def claim_words(c):
    words = re.sub(r"^(?:[CD](?:/[CD])?\d*[a-z]?|General):\s*", "", plain(c["claim"]))
    words = re.sub(r"^[CD]\d+[a-z]?(?:\s*[/–-]\s*[CD]?\d+[a-z]?)*\s+(?=[A-Z'\"(…])", "", words)
    words = re.sub(r"^T\s+\(Title\)\s+", "Title: ", words)
    words = re.sub(r"^Image:\s+", "", words)  # 'Image: N1 = …' (the lead already says 'Figure shows')  # 'T (Title) PROTACs …'   # 'C3–C5 Image…'
    return words.rstrip(".")


def strip_claim_ids(text, claims):
    """Remove '(claim B5 Contradicted)'-style asides and replace other claim-ID references with the
    claims' own words, so the text reads without the internal IDs."""
    original = text
    text = re.sub(r"\s*\(claims?\s+" + ID_LIST + r"[^)]*\)", "", text)

    def words(m):
        hits = _claims_in(m.group(2), claims)
        if not hits:
            return m.group(0)
        quoted = [f'"{claim_words(c)}"' for c in hits]
        listed = quoted[0] if len(quoted) == 1 else ", ".join(quoted[:-1]) + " and " + quoted[-1]
        return ("the claim " if len(hits) == 1 else "the claims ") + listed

    # "claim(s) X…" anywhere, and bare ID ranges such as "C1–C3" (bare single IDs are left alone,
    # since names like G1 or S are also cell-cycle phases).
    text = re.sub(r"\b(claims?\s+)(" + ID_LIST + r")\b", words, text)
    text = re.sub(r"\b()([A-Z]\d+[a-z]?\s*[–-]\s*[A-Z]?\d+[a-z]?)\b", words, text)
    # Tidy spacing only where an ID was removed; other double spaces may be what an issue reports.
    return re.sub(r"\s{2,}", " ", text).strip() if text != original else text.strip()


def _sentences(text):
    """Split into sentences, ignoring full stops inside double quotes."""
    out, start, in_q = [], 0, False
    for i, ch in enumerate(text):
        if ch == '"':
            in_q = not in_q
            # A sentence that ends inside a quotation: ... S phase." But ...
            if not in_q and i > 0 and text[i - 1] in ".!?" and (i + 1 == len(text) or text[i + 1].isspace()):
                out.append(text[start:i + 1].strip())
                start = i + 1
        elif ch == "." and not in_q and (i + 1 == len(text) or text[i + 1].isspace()):
            out.append(text[start:i + 1].strip())
            start = i + 1
    if text[start:].strip():
        out.append(text[start:].strip())
    return out


# Checker remarks about the textbook figure or about the check itself, not about what the source says.
_NOTE_WORDS = re.compile(r"\b(drawing|drawn|caption|figure|image|infographic|textbook|panels?|could not|snippet|"
                         r"simplification|overstatement)\b", re.I)


def plain_source(source, figure_claims=()):
    """A claim's source in plain words, with bare PMIDs and NCBI Bookshelf IDs labeled. A bare name
    such as "SEER" takes its link from another claim of the same figure that gives one."""
    linked = [i.strip() for c in figure_claims for i in plain(c["source"]).split(";") if "http" in i]
    items = []
    for item in [i.strip() for i in plain(source).split(";") if i.strip()]:
        if "http" not in item and re.fullmatch(r"[A-Za-z]+", item):
            item = next((l for l in linked if re.match(re.escape(item) + r"\b", l)), item)
        if re.fullmatch(r"\d{7,9}(\s*\(https?://\S+\))?", item):
            item = "PMID " + item
        m = re.fullmatch(r"(NBK\d+)", item)
        if m:
            item = f"NCBI Bookshelf {m.group(1)} (https://www.ncbi.nlm.nih.gov/books/{m.group(1)}/)"
        items.append(item)
    return "; ".join(items)


def split_passage(passage):
    """Split a claim's passage into (what the source says, quoted passage, checker's note)."""
    passage = plain(passage)
    says, quotes, notes = [], [], []
    for s in (x.lstrip("/ ") for x in _sentences(passage)):
        quoted = re.findall(r'"[^"]+"', s)
        tail = s.rsplit('"', 1)[-1] if quoted else ""
        if quoted and sum(map(len, quoted)) >= 0.5 * len(s) and (len(tail.strip(" .;,)")) <= 3 or re.fullmatch(r"\s*\([^()]*\)[.;,]?\s*", tail)):
            # Mostly quotation, ending with the quote. Text before the first quote is an attribution
            # ("Alberts:", "The review says:"), the checker's summary ("The checkpoint exists:"), or
            # the subject of a quoted predicate ('Th1 cells "provide important help"'). A '/' between
            # quotes only separates them.
            raw_lead = s.split('"', 1)[0].strip().lstrip("/ ")
            lead = raw_lead.rstrip(":;,( ").strip()
            attribution = lead and (len(lead.split()) == 1 or re.search(r"\b(says?|states?|writes?)$", lead))
            if lead and not attribution and not raw_lead.endswith(":"):
                if len(quoted) == 1:
                    quotes.append(s.rstrip("."))
                else:  # 'HIV was isolated as "a lentivirus"; "…"; "…"' keeps its subject on the first quote
                    quotes += [f"{raw_lead.rstrip()} {quoted[0]}"] + quoted[1:]
                continue
            if lead and not attribution:
                says.append(lead + ".")
            for k, q in enumerate(quoted):
                quotes.append(f"{lead}: {q}" if attribution and k == 0 else q)
        elif _NOTE_WORDS.search(s):
            notes.append(s)
        else:
            says.append(s)
    return " ".join(says), " … ".join(quotes), " ".join(notes)


FIGURE_TEXT = {"text": ""}  # the current figure's caption, claims, passages and issues; set in review_cells()


def _is_term(word):
    """True for a capitalized term such as 'Treg' or a name such as 'Virchow': the figure's text never
    writes it in lowercase but does capitalize it mid-sentence, after a lowercase word or comma (singular and plural count together)."""
    text = FIGURE_TEXT["text"]
    forms = r"(?:" + re.escape(word.rstrip("s")) + r"s?)"
    if re.search(r"\b" + forms.lower() + r"\b", text):
        return False
    return bool(re.search(r"(?:\b[a-z]{2,}|,)\s+" + forms + r"\b", text))  # after a word or comma, not a sentence end


def _lower_first(words):
    first = words.split(" ", 1)[0]
    if _is_term(first):
        return words
    # "A generalized cell" -> "a generalized cell"; keeps "GUA", "CDK" and single letters such as "N"
    if first.istitle() and first.isalpha() and (len(first) > 1 or first == "A"):
        return words[0].lower() + words[1:]
    return words


def describe_claim(c, extra_sources=(), figure_claims=()):
    """Plain-word evidence: what the figure/caption says, what the source says, source, passage, note."""
    words = claim_words(c)
    if c["from"] == "caption" or c["from"].startswith("caption ("):
        lead = "Caption says"
    elif c["from"] == "caption and description":
        lead = "Caption and figure say"
    else:
        lead = "Figure says" if words.startswith('"') else "Figure shows"
    parts = [f"{lead}: {_lower_first(words)}."]
    if verdict(c).startswith("Not found"):
        m = re.match(r"Not found\s*(?:\(([^)]*)\))?\s*(.*)", verdict(c))
        qual = m.group(1) or ""
        qual = f" {qual}" if qual.startswith("as ") else (f" ({qual})" if qual else "")
        parts.append(f"Source says: no allowed source ({ALLOWED_SOURCES}) confirmed this{qual}.")
        tail = m.group(2).strip().lstrip(".;, ")
        if tail:  # 'Not found (this model); general concept supported'
            parts.append(tail[0].upper() + tail[1:] + ("" if tail.endswith(".") else "."))
        if extra_sources:
            parts.append("Source checked: " + "; ".join(extra_sources) + ".")
        return " ".join(parts)
    says, quotes, notes = split_passage(c["passage"])
    if says:
        parts.append(f"Source says: {says}")
    src = c["source"]
    if src.strip().lower().rstrip(".") in ("same", "as above") and c in figure_claims:
        k = list(figure_claims).index(c)  # 'same' means the source of the claim before it
        while k > 0 and figure_claims[k]["source"].strip().lower().rstrip(".") in ("same", "as above"):
            k -= 1
        src = figure_claims[k]["source"]
    parts.append("Source: " + "; ".join([plain_source(src, figure_claims)] + list(extra_sources)) + ".")
    if quotes:
        parts.append(f"Passage: {quotes}")
    if notes:
        parts.append(f"Note: {notes}")
    return " ".join(parts)


# ---------- issues that cite a source directly ----------

_FILE_REF = re.compile(r"^(Chapter_\d+_figures_\w+\.md|Inventory)\b", re.I)


def cites_source(evidence):
    """True when an issue's evidence names an outside source: a link, PMID, NCBI book or NCI page."""
    return bool(re.search(r"https?://|\bPMIDs?\b|\bNBK\d+|\bNCI\b|\bSEER\b|cancer\.gov", evidence))


def _source_keys(text):
    """Identifiers that let an issue's evidence and a claim's source be matched: PMIDs and other
    long numbers (e.g. NCI image IDs), NCBI book IDs, and SEER."""
    keys = set(re.findall(r"\b\d{4,9}\b|NBK\d+", text))
    return keys | ({"SEER"} if "SEER" in text else set())


_MATCH_STOPWORDS = {"the", "and", "source", "text", "seer", "nci", "caption", "figure", "image", "also",
                    "with", "that", "thi", "not", "are", "wa", "from", "for", "page", "drawn", "drawing"}


def _words(text):
    words = {w.rstrip("s") for w in re.findall(r"[a-z0-9/–-]{3,}", text.lower())}
    return words - _MATCH_STOPWORDS


def best_source_claim(iss, claims):
    """The claim, of any verdict, that shares a source with the issue and overlaps its wording most."""
    keys = _source_keys(iss["evidence"])
    issue_words = _words(iss["description"])
    best, best_score = None, 0
    for c in claims:
        if not keys & _source_keys(c["source"] + " " + " ".join(c["source_urls"])):
            continue
        score = 2 * len(issue_words & _words(c["claim"])) + len(issue_words & _words(c["passage"]))
        if score > best_score:
            best, best_score = c, score
    return best


def extra_sources(evidence, claim):
    """PMIDs or links the issue cites that the matched claim's source does not already list."""
    have = _source_keys(claim["source"] + " " + " ".join(claim["source_urls"]))
    extra = [f"PMID {p}" for p in re.findall(r"\b\d{7,9}\b", evidence) if p not in have]
    listed = claim["source"] + " " + " ".join(claim["source_urls"])
    extra += [u for u in re.findall(r"https?://[^\s;]+", evidence)
              if not (_source_keys(u) & have) and u.rstrip(".,)") not in listed]
    return list(dict.fromkeys(extra))


def issue_sources(iss):
    """The parts of an issue's evidence that name outside sources, not the working files."""
    return [p.strip() for p in _split_outside_parens(iss["evidence"]) if p.strip() and not _FILE_REF.match(p.strip())]


def _split_outside_parens(text, sep=";"):
    """Split on `sep` only where it is not inside parentheses."""
    parts, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        depth += (ch == "(") - (ch == ")")
        if ch == sep and depth <= 0:
            parts.append(text[start:i])
            start = i + 1
    return parts + [text[start:]]


def describe_issue_source(iss, loc, fig_no=None):
    """Fallback when no claim shares the issue's source: the issue in brief plus the cited source."""
    lead = {IMAGE: "Figure shows", CAPTION: "Caption says", BOTH: "Figure and caption"}[loc]
    sources = issue_sources(iss)
    fc = CLAIMS_BY_FIGURE.get(fig_no, [])
    raw = iss["description"]
    if fig_no and cites_report_sections(iss["evidence"], fig_no):
        raw = strip_bare_labels(raw, fc)
    desc = replace_row_refs(strip_claim_ids(drop_label_asides(raw, fc), fc), fig_no)
    return f"{lead}: {_lower_first(desc.rstrip('.'))}. Source: {'; '.join(sources)}."


# ---------- issue location and summary ----------

_IMAGE_WORDS = re.compile(r"\b(image|drawn|drawing|panels?|labels?|labeled|cells?|figure(?! number))\b", re.I)


def issue_location(iss):
    desc, ev = iss["description"], iss["evidence"].lower()
    mentions_caption = re.search(r"\bcaption", desc, re.I)
    if mentions_caption and _IMAGE_WORDS.search(desc):
        return BOTH
    if mentions_caption or "inventory" in ev:
        return CAPTION
    return IMAGE


def _count(n, singular, plural=None):
    return f"{n} {singular if n == 1 else (plural or singular + 's')}"


KIND_PHRASES = [  # (kind, location) -> (singular, plural)
    (("factual", IMAGE), ("factual error in the image", "factual errors in the image")),
    (("factual", BOTH), ("factual error where image and caption disagree", "factual errors where image and caption disagree")),
    (("factual", CAPTION), ("factual error in the caption", "factual errors in the caption")),
    (("unconfirmed", IMAGE), ("unconfirmed point in the image", "unconfirmed points in the image")),
    (("unconfirmed", BOTH), ("unconfirmed image–caption point", "unconfirmed image–caption points")),
    (("unconfirmed", CAPTION), ("unconfirmed statement in the caption", "unconfirmed statements in the caption")),
    (("unclear", IMAGE), ("unclear drawing detail", "unclear drawing details")),
    (("unclear", BOTH), ("image–caption mismatch", "image–caption mismatches")),
    (("unclear", CAPTION), ("unclear caption statement", "unclear caption statements")),
]


def why_summary(tagged):
    """One line such as '1 factual error in the image; 4 unclear drawing details; 3 editorial'."""
    counts = {}
    editorial = 0
    for iss, loc, linked in tagged:
        if iss["type"] == "editorial":
            editorial += 1
            continue
        if any(verdict(c).startswith("Not found") for c in linked) and iss["type"] != "factual error":
            kind = "unconfirmed"
        else:
            kind = "factual" if iss["type"] == "factual error" else "unclear"
        counts[(kind, loc)] = counts.get((kind, loc), 0) + 1
    parts = [_count(counts[key], s, p) for key, (s, p) in KIND_PHRASES if counts.get(key)]
    if editorial:
        parts.append(f"{editorial} editorial")
    return "; ".join(parts)


def review_cells(fig):
    """(why cell, issues cell, evidence cell, evidence claim ids, issue tags) for one figure."""
    if fig["verdict"].startswith("Pass"):
        return "Passes; no issues.", "None", "None", [], []
    claims = fig["claims"]
    FIGURE_TEXT["text"] = " ".join([fig["caption"]] + [c["claim"] + " " + c["passage"] for c in claims]
                                   + [i["description"] for i in fig["issues"]])
    bad = [c for c in claims if needs_evidence(c)]
    issues = sorted(fig["issues"], key=lambda i: i["urgency"])  # stable: JSON order within a level
    tagged, quote_only = [], []
    for iss in issues:
        text = iss["description"] + " " + iss["evidence"]
        cited = cited_claims(text, bad, fig["figure"])
        cited += [c for c in label_aside_claims(iss["description"], bad) if c not in cited]
        if cites_report_sections(iss["evidence"], fig["figure"]):
            cited += [c for c in report_section_claims(iss["evidence"], fig["figure"], bad) if c not in cited]
        quoted = [c for c in quoted_claims(text, bad) if c not in cited]
        tagged.append((iss, issue_location(iss), cited + quoted))
        quote_only.append(quoted)
    texts = [iss["description"] + " " + iss["evidence"] for iss in issues]
    for ci, k in shared_label_claims(texts, bad).items():
        if bad[ci] not in tagged[k][2]:
            tagged[k][2].append(bad[ci])
    # Issues that cite the figure's fact-check without naming a claim ("16.4.1 fact-check and Method
    # limits"): a Contradicted or Not found claim nothing else reaches goes to the one such issue whose
    # wording it matches best, if that match covers at least a quarter of its words and is unique (a tie
    # is broken by how much of the claim's source passage the issue repeats).
    general = [k for k, (iss, _, _) in enumerate(tagged) if _cites_fact_check_only(iss["evidence"], fig["figure"])]
    reached = {id(c) for _, _, linked in tagged for c in linked}
    for c in bad:
        if id(c) in reached or not general:
            continue
        cw, pw = _words(claim_words(c)), _words(c["passage"])
        scores = sorted(((len(cw & _words(tagged[k][0]["description"])) / max(1, len(cw)),
                          len(pw & _words(tagged[k][0]["description"])), k) for k in general), reverse=True)
        best, k = scores[0][:2], scores[0][2]
        if best[0] >= 0.25 and (len(scores) == 1 or best > scores[1][:2]):
            tagged[k][2].append(c)
    # Still untied: an issue that cites the figure's fact-check in any form and repeats at least 60% of
    # the claim's words (13.5.2's credit issue names 'Terese Winslow' but cites only the 'reuse rights' row).
    citing = [k for k, (iss, _, _) in enumerate(tagged)
              if any(re.search(re.escape(fig["figure"]) + r"\b.*(?i:fact-check)\b", seg)
                     for seg in _split_outside_parens(iss["evidence"]))]
    reached = {id(c) for _, _, linked in tagged for c in linked}
    for c in bad:
        if id(c) in reached or not citing:
            continue
        cw = _words(claim_words(c))
        scores = sorted(((len(cw & _words(tagged[k][0]["description"])) / max(1, len(cw)), k) for k in citing),
                        reverse=True)
        if scores[0][0] >= 0.6 and (len(scores) == 1 or scores[0][0] > scores[1][0]):
            tagged[scores[0][1]][2].append(c)
    issue_lines, ev_lines, used = [], [], []
    for n, (iss, loc, linked) in enumerate(tagged, start=1):
        raw = iss["description"]
        if cites_report_sections(iss["evidence"], fig["figure"]):
            raw = strip_bare_labels(raw, claims)
        desc = plain_note(replace_row_refs(strip_claim_ids(drop_label_asides(raw, claims), claims),
                                           fig["figure"]))
        issue_lines.append(f"{n}. [{loc} · Level {iss['urgency']}, {iss['type']}] {note_label_refs(desc)}")
        if linked:
            # A claim linked only because the issue quotes it keeps the outside source the issue cites.
            own = issue_sources(iss) if cites_source(iss["evidence"]) else []
            ev_lines.append(f"{n}. " + " Also: ".join(
                describe_claim(c, own if c in quote_only[n - 1] else (), claims) for c in linked))
            used += [c["id"] for c in linked if c["id"] not in used]
        elif cites_source(iss["evidence"]):
            c = best_source_claim(iss, claims)
            ev_lines.append(f"{n}. " + (describe_claim(c, extra_sources(iss["evidence"], c), claims) if c
                                         else describe_issue_source(iss, loc, fig["figure"])))
            if c and c["id"] not in used:  # it has an entry now, so it is not "Not tied" below
                used.append(c["id"])
    n = len(tagged)
    for c in bad:
        if c["id"] not in used:
            n += 1
            ev_lines.append(f"{n}. Not tied to any issue above. {describe_claim(c)}")
            used.append(c["id"])
    evidence = "\n".join(plain_note(line) for line in ev_lines) or ("None: no issue here depends on an outside source; "
                                       "each can be checked in the image and caption.")
    return (why_summary(tagged) or "No issues listed.", "\n".join(issue_lines) or "None", evidence,
            used, [(n, loc) for n, (_, loc, _) in enumerate(tagged, start=1)])


def text_height_pt(text, width_chars):
    """Rough height needed to show wrapped text in a column of the given width."""
    if text is None:
        return 0
    per_line = max(1, int(width_chars * 0.95))
    lines = sum(max(1, math.ceil(len(line) / per_line)) for line in str(text).split("\n"))
    return lines * LINE_PT + ROW_PAD_PT


WIDEN_COLS = ("Caption", "Issues to review", "Evidence")


def fitted_widths(rows):
    """REVIEW_WIDTHS, except that Caption, Issues to review and Evidence are each widened, one character at
    a time, just until every row's text in that column fits within Excel's maximum row height.
    Chapters whose rows already fit keep the default widths."""
    widths = list(REVIEW_WIDTHS)
    for name in WIDEN_COLS:
        i = REVIEW_HEADERS.index(name)
        while any(text_height_pt(row[i], widths[i]) > MAX_ROW_PT for row in rows):
            widths[i] += 1
    return widths


# ---------- workbook ----------

_IMAGE_PATH = re.compile(r"[\w./-]+\.(?:png|jpe?g|gif|svg|webp)\b", re.I)


def resolve_images(fig, images_dir):
    """Same rules as build_figures_workbook.py: several image_files allowed; a missing linked file is
    replaced by intended_image_file when that exists, and the substitution is noted. An image_file may
    carry a note naming the intended file, e.g. 'public/images/24-3-1.jpg (MISSING; the existing file
    public/images/24-3-1.gif was checked as the intended image)'; the first path is the linked file
    and a later one that exists is the intended file."""
    entries = fig.get("image_files") or [fig["image_file"]]
    found, missing, notes = [], [], []
    for entry in entries:
        paths = _IMAGE_PATH.findall(entry)
        name = os.path.basename(paths[0] if paths else entry)
        if os.path.isfile(os.path.join(images_dir, name)):
            found.append(name)
            continue
        alts = [fig.get("intended_image_file") or ""] + paths[1:]
        alt = next((os.path.basename(a) for a in alts if a and os.path.isfile(os.path.join(images_dir, os.path.basename(a)))), "")
        if alt:
            found.append(alt)
            notes.append(f"Linked file {name} not found; thumbnail shows intended file {alt}")
        else:
            missing.append(name)
    return found, missing, notes


def svg_to_png(path, out_dir, size_px=1500):
    """Render an SVG to a PNG in out_dir (the SVG itself is only read) and return the PNG's path.
    Uses macOS QuickLook (qlmanage), which renders into a square canvas, so the result is cropped
    back to the SVG's own viewBox proportions."""
    if not shutil.which("qlmanage"):
        raise RuntimeError("qlmanage not found; cannot render " + os.path.basename(path))
    subprocess.run(["qlmanage", "-t", "-s", str(size_px), "-o", out_dir, path],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    rendered = os.path.join(out_dir, os.path.basename(path) + ".png")
    with open(path, encoding="utf-8", errors="ignore") as f:
        head = f.read(4000)
    m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', head)
    with PILImage.open(rendered) as im:
        im.load()
        if m:
            vw, vh = float(m.group(1)), float(m.group(2))
            side = im.width
            w, h = (side, round(side * vh / vw)) if vw >= vh else (round(side * vw / vh), side)
            left, top = (im.width - w) // 2, (im.height - h) // 2
            im = im.crop((left, top, left + w, top + h))
        out = os.path.join(out_dir, os.path.basename(path) + ".cropped.png")
        im.save(out)
    return out


def thumbnail(path, max_row_pt):
    """make_thumbnail, with SVGs first rendered to a temporary PNG."""
    if not path.lower().endswith(".svg"):
        return make_thumbnail(path, max_row_pt)
    with tempfile.TemporaryDirectory() as tmp:
        return make_thumbnail(svg_to_png(path, tmp), max_row_pt)


def build_review(wb, figures, images_dir):
    ws = wb.create_sheet("Review")
    rows, image_paths, report = [], [], []
    for fig in figures:
        found, missing, notes = resolve_images(fig, images_dir)
        image_paths.append([os.path.join(images_dir, n) for n in found])
        image_cell = "\n".join(f"Image not found: images/{n}" for n in missing) or None
        full_size = "\n".join([f"images/{n}" for n in found] + notes) or "—"
        location = f"{fig['mdx_file']}:{fig['mdx_line']}\n{note_label_refs(fig['section'])}"
        why, issues_cell, evidence_cell, ev_ids, tags = review_cells(fig)
        urgency = fig["urgency"] if fig["urgency"] is not None else "None"
        rows.append([fig["figure"], image_cell, full_size, location, fig["caption"], fig["verdict"], why,
                     urgency, issues_cell, evidence_cell, None, None, None, None, None])
        report.append({"figure": fig["figure"], "evidence_ids": ev_ids, "tags": tags})
    widths = fitted_widths(rows)
    for name in WIDEN_COLS:
        i = REVIEW_HEADERS.index(name)
        if widths[i] != REVIEW_WIDTHS[i]:
            print(f"Widened {name} from {REVIEW_WIDTHS[i]} to {widths[i]} so every row fits")
    last = write_table(ws, REVIEW_HEADERS, rows, widths, REVIEWER_COLS)
    ws.row_dimensions[1].height = 32

    img_col = col_of(REVIEW_HEADERS, "Image")
    img_idx = column_index_from_string(img_col)
    link_idx = REVIEW_HEADERS.index("Full-size Image") + 1
    urg_idx = REVIEW_HEADERS.index("Urgency") + 1
    embedded = 0
    for r, paths in enumerate(image_paths, start=2):
        image_pt = 0
        if paths:
            share_pt = (MAX_ROW_PT - (len(paths) - 1) * GAP_PX * PX_TO_PT) / len(paths)
            y = 0
            for path in paths:
                buf, w, h = thumbnail(path, share_pt)
                img = XLImage(buf)
                img.width, img.height = w, h
                if y == 0:
                    ws.add_image(img, f"{img_col}{r}")
                else:
                    img.anchor = OneCellAnchor(
                        _from=AnchorMarker(col=img_idx - 1, row=r - 1, colOff=0, rowOff=pixels_to_EMU(y)),
                        ext=XDRPositiveSize2D(pixels_to_EMU(w), pixels_to_EMU(h)))
                    ws.add_image(img)
                y += h + GAP_PX
                embedded += 1
            image_pt = (y - GAP_PX) * PX_TO_PT + ROW_PAD_PT
            link = ws.cell(r, link_idx)
            link.hyperlink = link.value.split("\n")[0]  # relative; Excel allows one link per cell
            link.font = Font(name=FONT, color="0563C1", underline="single")
        text_need = {REVIEW_HEADERS[c - 1]: text_height_pt(ws.cell(r, c).value, widths[c - 1])
                     for c in range(1, len(REVIEW_HEADERS) + 1) if c != img_idx}
        tallest = max(text_need, key=text_need.get)
        report[r - 2].update(image_pt=image_pt, text_pt=text_need[tallest], tallest_col=tallest)
        ws.row_dimensions[r].height = min(max(image_pt, text_need[tallest], 2 * LINE_PT), MAX_ROW_PT)

        cell = ws.cell(r, urg_idx)
        if isinstance(cell.value, int) and cell.value in URGENCY_STYLES:
            cell.fill, cell.font = URGENCY_STYLES[cell.value]
    for name in ("Urgency", "Verdict", "Reviewer Agrees with Verdict", "Reviewer Urgency"):
        c = REVIEW_HEADERS.index(name) + 1
        for r in range(2, last + 1):
            ws.cell(r, c).alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)

    add_dropdown(ws, col_of(REVIEW_HEADERS, "Reviewer Agrees with Verdict"), ["Yes", "No"], last,
                 "Do you agree with the verdict?")
    add_dropdown(ws, col_of(REVIEW_HEADERS, "Reviewer Urgency"), ["1", "2", "3", "None"], last,
                 "Your urgency for this figure (None = passes).")
    color_urgency(ws, col_of(REVIEW_HEADERS, "Reviewer Urgency"), last)
    print(f"Embedded {embedded} images for {sum(1 for p in image_paths if p)} of {len(figures)} figures")
    clipped = [f"{x['figure']} ({x['tallest_col']} needs ~{x['text_pt']:.0f} pt)"
               for x in report if x["text_pt"] > MAX_ROW_PT]
    if clipped:
        print(f"Warning: text exceeds Excel's maximum row height ({MAX_ROW_PT} pt): " + "; ".join(clipped))
    return last, report


def build_summary(ws, data, json_path, figures, review_last):
    chapter = data["chapter"]
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 90
    row = 1

    def put(label, value=None, bold_label=True):
        nonlocal row
        a = ws.cell(row, 1, label)
        a.font = BOLD_FONT if bold_label else BODY_FONT
        a.alignment = WRAP
        if value is not None:
            b = ws.cell(row, 2, value)
            b.font = BODY_FONT
            b.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")
        row += 1
        return row - 1

    def section(title):
        nonlocal row
        row += 1
        for col in (1, 2):
            c = ws.cell(row, col, title if col == 1 else None)
            c.font = HEADER_FONT
            c.fill = HEADER_FILL
        row += 1

    def level_row(lvl, value):
        r = put(f"Level {lvl}", value, bold_label=False)
        ws.cell(r, 1).fill, ws.cell(r, 1).font = URGENCY_STYLES[lvl]

    ws.cell(row, 1, f"Chapter {chapter} Figures Review").font = TITLE_FONT
    row += 2
    put("Chapter", chapter)
    put("Date generated", datetime.date.today().isoformat())
    put("Source JSON file", os.path.basename(json_path))
    put("Figures in JSON", len(figures))

    section("Urgency levels")
    for level, text in data["urgency_levels"].items():
        r = put(f"Level {level}", text)
        ws.cell(r, 1).fill, ws.cell(r, 1).font = URGENCY_STYLES[int(level)]

    vc, uc = col_of(REVIEW_HEADERS, "Verdict"), col_of(REVIEW_HEADERS, "Urgency")
    section("Figures by verdict")
    for v in VERDICTS:
        put(v, f'=COUNTIF(Review!${vc}$2:${vc}${review_last},"{v}")', bold_label=False)
    put("Total", f"=COUNTA(Review!$A$2:$A${review_last})")

    section("Figures by urgency")
    for lvl in (1, 2, 3):
        level_row(lvl, f"=COUNTIF(Review!${uc}$2:${uc}${review_last},{lvl})")
    put("None (passes)", f'=COUNTIF(Review!${uc}$2:${uc}${review_last},"None")', bold_label=False)

    # Issues are listed inside the Review cells rather than one per row, so these counts come from the JSON.
    all_issues = [i for f in figures for i in f["issues"]]
    section("Issues by urgency")
    for lvl in (1, 2, 3):
        level_row(lvl, sum(1 for i in all_issues if i["urgency"] == lvl))
    put("Total", len(all_issues))

    section("Issues by type")
    for t in ISSUE_TYPES:
        put(t, sum(1 for i in all_issues if i["type"] == t), bold_label=False)

    section("How to read and use the Review sheet")
    notes = [
        ("Where to write", "Only the pale-yellow columns on the Review sheet. Everything else is generated from the JSON and will be overwritten when the workbook is rebuilt."),
        ("Why it needs review", "A one-line count of the figure's issues by kind and where they are. Passing figures show \"Passes; no issues.\""),
        ("Issues to review", "Numbered 1., 2., 3. … in order of urgency, one per line. Each starts with where the problem is ([Image], [Caption] or [Image vs. caption]), then its urgency level and type."),
        ("Evidence", f"Only issues that depend on an outside source, under the same number as the issue: what the figure or caption says, what the source says, the source (link or PMID), the supporting passage and, where useful, a note from the checker. \"Unconfirmed\" means no allowed source ({ALLOWED_SOURCES}) confirmed the statement. Issues that can be checked by looking at the image or caption have no entry, because both are in the same row."),
        ("Reviewer columns", "Reviewer Agrees with Verdict: Yes or No. Reviewer Urgency: the level you would assign to the figure (1, 2, 3, or None if it should pass). False Positives: the numbers of any listed issues that are not real problems, e.g. 2, 5. Missed Issues: anything wrong with the figure that is not listed. Reviewer Comments: free text."),
        ("Example (Review row)", "Reviewer Agrees with Verdict = Yes · Reviewer Urgency = 2 · False Positives = 3, 6 · Reviewer Comments = \"Issue 1 is ambiguous rather than wrong; checked against Alberts NBK26856.\""),
        ("Chapter Notes", "Chapter-level observations that do not belong to a single figure."),
    ]
    for label, text in notes:
        put(label, text)
    ws.freeze_panes = "A2"


# Some chapters' note text (not just the "source" field) names the working files. These rewrites put
# it in plain words; check_no_working_files() warns about anything they miss.
NOTE_REWRITES = [
    (r"\bnot in the inventory\b", "not in the figure audit"),
    (r"\b([Tt])his report\b", r"\1his fact-check"),
    (r"\s*\(([^()]*?)\s+in the inventory\)", r" (\1)"),
    (r"\bInventory items resolved by the report\b", "Open points resolved by source checking"),
    (r"\bthe blind descriptions\b", "written descriptions of the images"),
    (r"\bblind descriptions\b", "written descriptions of the images"),
    (r"\bthe blind description\b", "the written description of the image"),
    (r"\s*\[JSON audit:[^\]]*\]", ""),
    (r"\bthe inventory\s*\(flags?\s+[\d–, and]+\)", "the chapter's figure audit"),
    (r"\bthe report's fact-check tables\b", "the fact-check tables"),
    (r"\b([Tt])he report('s)?(?=\W)", r"\1he fact-check\2"),
    (r"\b([Tt])he inventory('s)?(?=\W)", r"\1he figure audit\2"),
    (r"\bChapter_\d+_figures_report\.md\b", "the fact-check"),
    (r"\bInventory (?=fact-check)", "Figure-audit "),
    (r"\bthe Chapter (\d+) report\b", r"the Chapter \1 fact-check"),
    (r"\bReport reasoning\b", "The fact-check's reasoning"),
    (r"\b(figure audit) or report\b", r"\1 or fact-check"),
    (r"\breport (notes?|remarks?|summary|tables?)\b", r"fact-check \1"),
    (r"\bits blind description\b", "the written description of its image"),
    (r"\bblind description\b", "written description of the image"),
    (r"\bChapter_\d+_figures_inventory\.md\b", "the figure audit"),
    (r"\bChapter_\d+_figures_blind_descriptions\.md\b", "the written descriptions of the images"),
]
_WORKING_FILE_WORDS = re.compile(r"\bblind descriptions?\b|\binventory\b|\breport\b|_figures_\w+\.md\b|"
                                 r"(?<!search )(?<!Online )#\d|\bclaims?\s+#?[a-z]?\d|(?:\b\d+\.\d+(?:\.\d+)?,?\s+|fact-check\s+)rows?\s+[a-z]?\d|\bflags?\s+\d|\[JSON audit", re.I)


_FIG_NO = r"\b\d+\.\d+\.\d+\b"
_ONE_ID = ROW_ID + r"(?:–[A-Za-z]?\d+[a-z]?)?"
_FIGID = r"[A-Z]\d+[a-z]?(?:–[A-Z]?\d+[a-z]?)?(?:/[A-Z]?\d+[a-z]?)*(?!\w|\.\d)"
_ID_GROUP = _ONE_ID + r"(?:/" + _ONE_ID + r")*(?:\s+and\s+(?!#)" + _ONE_ID + r"(?:/" + _ONE_ID + r")*)*"
_ROW_REF = re.compile(r"(?P<fig>" + _FIG_NO + r")|(?:(?P<fc>Fact-check\s+)?\b(?P<row>rows?)\s+|(?<!search )#)(?P<id>" + _ID_GROUP +
                      r")\b|\b(?P<bare>d\d+)\b|(?:(?<=\d )|(?<=\bpart ))(?P<figid>" + _FIGID + _PAREN + r"(?:(?:,\s*|\s+and\s+)" + _FIGID + _PAREN + r")*)")
_FIG_LIST_BEFORE = re.compile(r"(" + _FIG_NO + r"(?:\s*(?:,|and)\s*" + _FIG_NO + r")*),?\s+(?:rows?\s+)?$")
_SEARCH_NO = re.compile(r"\bsearch(?:es)?\s+\(?\s*(?:#\d+\s*(?:,|and)\s*)*$")  # also 'searches (#5 and #8)'   # 'web searches #3 and #4'


def _after_figure(text, start):
    """True when a 'row N' follows a figure number ('14.2.2 row 4'), so it is a fact-check row."""
    return re.search(r"\b\d+\.\d+(?:\.\d+)?,?\s*$", text[:start]) is not None  # also '11.3.3, rows C1b' 


def _search_number(text, start):
    return text[start] == "#" and _SEARCH_NO.search(text[:start].rstrip() + " ") is not None
CLAIMS_BY_FIGURE = {}  # figure number -> claims, filled in main()


def _shown_words(c):
    """A claim's words; a claim written only as '(same)' takes the words of the claim before it."""
    words = claim_words(c)
    if words.strip("() ").lower() == "same":
        for claims in CLAIMS_BY_FIGURE.values():
            if c in claims and claims.index(c) > 0:
                return _shown_words(claims[claims.index(c) - 1])
    return words


def replace_row_refs(text, fig_no=None):
    """Replace claim row IDs ('14.2.2 row 4', '14.2.4 #1a', 'd2') with plain words. An ID followed by a
    parenthetical gives way to the parenthetical's words; otherwise the claim's own words are quoted.
    IDs belong to the last figure number named before them, else to `fig_no`."""
    out, pos, current = [], 0, fig_no
    for m in _ROW_REF.finditer(text):
        if m.group("fig"):
            current = m.group("fig")
            continue
        rid = m.group("id") or m.group("bare") or m.group("figid")
        if _search_number(text, m.start()) or (m.group("row") and not m.group("fc") and not _after_figure(text, m.start())):
            continue  # a search number, or a row of the drawing ('in row 2 of the image')
        if m.group("figid"):
            if not (_after_figure(text, m.start()) or text[:m.start()].endswith("part ")):
                continue
            # Each listed ID becomes its claim's words; a following parenthetical is kept as written.
            fc = CLAIMS_BY_FIGURE.get(current, [])
            numeric = all(not c["id"][:1].isalpha() for c in fc)
            group, rebuilt, last, ok = m.group("figid"), [], 0, True
            # Items are replaced where they stand, so separators and parentheticals stay as written:
            # '10.3.1 C1 ('prevent cancer' …), C5 (…) and D2 (…)'.
            for im in re.finditer(r"(?<![\w(])" + _FIGID, group):
                if _inside_parens(group, im.start()) and not group[:im.start()].endswith("part "):
                    continue  # IDs inside a kept parenthetical stay, except 'part C4b'
                piece = im.group(0)
                want = _norm_id(piece)
                alt = re.sub(r"^[cd](?=\d)", "", want) if numeric else want
                hits = ([c for c in fc if c["id"].lower() == piece.lower()]  # 'T2' before 'T2 (general)'
                        or [c for c in fc if _norm_id(c["id"]) in (want, alt)])
                if not hits:  # the label on the claim's own text ('C5'), or each half of 'C5/C6'
                    hits = _claims_with_label(piece, fc)
                    if not hits and "/" in piece:
                        parts = [_claims_with_label(p, fc) for p in piece.split("/")]
                        hits = [h[0] for h in parts if len(h) == 1] if all(len(h) == 1 for h in parts) else []
                if not hits or (len(hits) != 1 and "/" not in piece):
                    ok = False
                    break
                words = " / ".join((f"'{w}'" if '"' in w else f'"{w}"') for w in map(_shown_words, hits))
                rebuilt += [group[last:im.start()], words]
                last = im.end()
            if ok and rebuilt:
                out += [text[pos:m.start()], "".join(rebuilt) + group[last:]]
                pos = m.end()
            continue
        listed = _FIG_LIST_BEFORE.search(text[:m.start()])
        figs = re.findall(_FIG_NO, listed.group(1)) if listed else [current]
        rest = text[m.end():]
        paren = re.match(r"\s*\(((?:[^()]|\([^()]*\))*)\)", rest)
        if paren:
            out += [text[pos:m.start()], paren.group(1)]
            pos = m.end() + paren.end()
            continue
        hits = [c for c in CLAIMS_BY_FIGURE.get(current, []) if c["id"] == rid]
        if not hits and ("/" in rid or " and " in rid or len(figs) > 1 or rid[:1].isupper()):
            # 'rows C1–C2/C1–C5' after '11.3.2, 11.7.1 and 11.7.3': each ID in any of those figures.
            # A figure that numbers its claims 1, 2, 3 calls them C4 or D7 in notes: use claim 4 or 7.
            # 'C6/C7' may itself be one claim's ID, so each piece is tried whole before it is split.
            pieces = [_norm_id(i) for i in re.split(r"\s+and\s+", rid)]
            hits = []
            for f in figs:
                fc = CLAIMS_BY_FIGURE.get(f, [])
                ids = {_norm_id(c["id"]) for c in fc}
                numeric = all(not c["id"][:1].isalpha() for c in fc)
                for piece in pieces:
                    for want in ([piece] if piece in ids else piece.split("/")):
                        alt = re.sub(r"^[cd](?=\d)", "", want) if numeric else want
                        hits += [c for c in fc if _norm_id(c["id"]) in (want, alt) and c not in hits]
        if not hits:
            continue
        words = " / ".join(dict.fromkeys((f"'{w}'" if '"' in w else f'"{w}"') for w in (_shown_words(c) for c in hits)))
        token = re.match(r"\s+([^\s,.;:()]+)", rest)
        if token and re.search(r"(?<!\w)" + re.escape(token.group(1)) + r"(?!\w)", words):  # '#15 LIF' -> 'LIF (in "iCAF IL6, LIF (and IL11)")'
            out += [text[pos:m.start()], f"{token.group(1)} (in {words})"]
            pos = m.end() + token.end()
        else:
            out += [text[pos:m.start()], words]
            pos = m.end()
    out.append(text[pos:])
    return replace_claim_refs("".join(out), fig_no)


def replace_claim_refs(text, fig_no=None):
    """Replace 'claim 2' with 'claim "<its words>"'. The claim belongs to the last figure number named
    before it, else to `fig_no`. With neither (a chapter note), a figure is used only when it is the one
    figure with that ID, or when its claim shares the most words with the sentence around the ID."""
    def sub(m):
        figs = re.findall(_FIG_NO, text[:m.start()])
        fig = figs[-1] if figs else fig_no
        rid = m.group(2)
        if fig:
            hits = ([c for c in CLAIMS_BY_FIGURE.get(fig, []) if c["id"] == rid]
                    or _nth_description_claim(rid, CLAIMS_BY_FIGURE.get(fig, [])))
        else:
            cands = [c for cl in CLAIMS_BY_FIGURE.values() for c in cl if c["id"] == rid]
            context = _words(re.split(r"(?<=[.;])\s", text[:m.start()])[-1] + text[m.end():m.end() + 80])
            scored = sorted(((len(context & _words(c["claim"] + " " + c["passage"] + " " + c["source"])), k)
                             for k, c in enumerate(cands)), reverse=True)
            unique = scored and scored[0][0] > 0 and (len(scored) == 1 or scored[0][0] > scored[1][0])
            hits = [cands[scored[0][1]]] if len(cands) == 1 or unique else []
        if len(hits) != 1:
            return m.group(0)
        w = claim_words(hits[0])
        return m.group(1) + (f"'{w}'" if '"' in w else f'"{w}"')

    def sub_list(m):
        # 'claims 2, 4, 5 and 8', 'claims 5, 6–7 and D1': each item by ID, caption-row label or D-number.
        figs = re.findall(_FIG_NO, text[:m.start()])
        fig = figs[-1] if figs else fig_no
        # Items may each carry a parenthetical: "claims D1 (the 'no longer needed' part) and D4".
        parts = re.findall(r"(" + item + r")(" + _PAREN + r")", m.group(2))
        if fig:
            found = [_claim_by_label(i, CLAIMS_BY_FIGURE.get(fig, [])) for i, _ in parts]
        else:  # no figure named: use the one figure whose claims all the items name
            options = [[_claim_by_label(i, fc) for i, _ in parts] for fc in CLAIMS_BY_FIGURE.values()]
            options = [o for o in options if None not in o]
            found = options[0] if len(options) == 1 else [None]
        if not parts or None in found:
            return m.group(0)
        shown = [(f"'{w}'" if '"' in w else f'"{w}"') + p for w, (_, p) in zip(map(claim_words, found), parts)]
        return m.group(1) + (shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + " and " + shown[-1])

    text = re.sub(r"\b(claim\s+)(" + ROW_ID + r")\b(?!\.\d)", sub, text)
    item = r"(?:" + ROW_ID + r"(?:[–/]" + ROW_ID + r")?|T\b(?!-))"  # 'T' is the title claim, 'T (Title) …'
    def sub_start(m):
        # 'D1 is mentioned in …' at the start of a sentence -> 'The claim "…" is mentioned in …'
        figs = re.findall(_FIG_NO, text[:m.start()])
        fig = figs[-1] if figs else fig_no
        pools = [CLAIMS_BY_FIGURE.get(fig, [])] if fig else list(CLAIMS_BY_FIGURE.values())
        found = [c for fc in pools for c in [_claim_by_label(m.group(1), fc)] if c]
        if len(found) != 1:
            return m.group(0)
        w = claim_words(found[0])
        return "The claim " + (f"'{w}'" if '"' in w else f'"{w}"')

    text = re.sub(r"(?:(?<=^)|(?<=[.;] ))([CD]\d+[a-z]?)(?= (?:is|was|are)\b)", sub_start, text)
    return re.sub(r"\b([Cc]laims?\s+)(" + item + _PAREN + r"(?:(?:\s*,\s*|\s+and\s+)" + item + _PAREN + r")*)(?![\w.–]\d|\w)",
                  sub_list, text)


def _claim_by_label(item, claims):
    """One claim of a figure named by its ID, its caption-row label ('6' -> 'C6 …', '6–7' -> 'C6–C7 …')
    or its place among the 'D: …' claims ('D1'); None if not exactly one."""
    exact = [c for c in claims if c["id"] == item]
    if len(exact) == 1:
        return exact[0]
    by_text = _claims_with_label(item, claims)  # 'C4', 'C2/C3' written on the claim itself
    if len(by_text) == 1:
        return by_text[0]
    labelled = []
    for c in claims:
        if item == "T" and re.match(r"T\s+\(Title\)", c["claim"]):
            labelled.append(c)
        lead = re.match(r"([CD]\d+[a-z]?(?:[–/][CD]?\d+[a-z]?)*)\s", c["claim"])
        if lead and re.sub(r"[CD]", "", lead.group(1)) == item:
            labelled.append(c)
    if len(labelled) == 1:
        return labelled[0]
    nth = _nth_description_claim(item, claims)
    return nth[0] if len(nth) == 1 else None


# Some chapters label their notes the way the figure audit did ('D1: the peritoneal subsection is
# duplicated'); the label is dropped and references to it ('see D1', '(D1)') name the note's number.
_NOTE_LABEL = r"^([A-Z]\d+[a-z]?):\s+"
NOTE_LABELS = {}


def _drop_note_label(text):
    """'D1: the peritoneal subsection …' -> 'The peritoneal subsection …'."""
    if not re.match(_NOTE_LABEL, text):
        return text
    rest = re.sub(_NOTE_LABEL, "", text)
    return rest[:1].upper() + rest[1:]


def note_label_refs(text):
    if not NOTE_LABELS:
        return text
    return re.sub(r"\b(" + "|".join(map(re.escape, NOTE_LABELS)) + r")\b(?![.–]\d|:)",
                  lambda m: f"Chapter Note {NOTE_LABELS[m.group(1)]}", text)


def plain_note(text):
    for pattern, repl in NOTE_REWRITES:
        text = re.sub(pattern, repl, text)
    return text


def _inside_parens(text, i):
    return text[:i].count("(") > text[:i].count(")")


def _figure_claim_id(text):
    """A real claim ID written after its figure number, e.g. '28.5.1 T2' (not '5.2 L84' or '14.2.4 M1')."""
    for m in re.finditer(r"(" + _FIG_NO + r"),?\s+(" + _FIGID + r")", text):
        ids = {_norm_id(c["id"]) for c in CLAIMS_BY_FIGURE.get(m.group(1), [])}
        labels = {(_text_label(c) or "").lower() for c in CLAIMS_BY_FIGURE.get(m.group(1), [])}
        parts = [m.group(2)] + m.group(2).split("/")
        if any(_norm_id(p) in ids or p.lower() in labels for p in parts):
            return True
    return False


def check_no_working_files(wb):
    def flagged(text):
        return (any(not _search_number(text, m.start()) for m in _WORKING_FILE_WORDS.finditer(text))
                or _figure_claim_id(text))
    hits = [f"{ws.title}!{c.coordinate}" for ws in wb for row in ws.iter_rows() for c in row
            if isinstance(c.value, str) and flagged(c.value)]
    if hits:
        print("Warning: cells still name working files: " + ", ".join(hits))


def main(json_path):
    json_path = os.path.abspath(json_path)
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    chapter = data["chapter"]
    figures = data["figures"]
    out_dir = os.path.dirname(json_path)
    out_path = os.path.join(out_dir, f"Chapter_{chapter}_figures_review_v2.xlsx")

    CLAIMS_BY_FIGURE.update({f["figure"]: f["claims"] for f in figures})
    NOTE_LABELS.clear()
    NOTE_LABELS.update({m.group(1): n for n, note in enumerate(data["chapter_notes"], start=1)
                        if (m := re.match(_NOTE_LABEL, note["note"]))})
    wb = Workbook()
    summary = wb.active
    summary.title = "Summary"
    review_last, report = build_review(wb, figures, os.path.join(out_dir, "images"))

    # The notes' "source" field names working files, so it is left out of the workbook.
    ws_notes = wb.create_sheet("Chapter Notes")
    note_rows = [[n, note_label_refs(plain_note(replace_row_refs(_drop_note_label(note["note"]))))]
                 for n, note in enumerate(data["chapter_notes"], start=1)]
    write_table(ws_notes, ["#", "Note"], note_rows, [5, 120])

    build_summary(summary, data, json_path, figures, review_last)
    check_no_working_files(wb)
    wb.calculation.fullCalcOnLoad = True
    wb.save(out_path)
    print(out_path)
    return out_path, report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python build_figures_review_v2.py path/to/Chapter_N_figures_data.json")
    main(sys.argv[1])
