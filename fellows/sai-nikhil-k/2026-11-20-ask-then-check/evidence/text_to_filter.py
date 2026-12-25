#!/usr/bin/env python3
"""text_to_filter.py — a laptop-sized test of one claim in Netflix's post.

The post ("The AI Evolution of Graph Search at Netflix", Netflix Technology Blog,
Jan 26 2026) says of controlled-vocabulary values: "Not providing the values
wasn't an option as we needed to ground the LLMs generated statements- without
them, the LLM would frequently hallucinate values that did not exist." It also
describes a deterministic check (parse, then validate fields and values against
the index) with an optional feedback loop to the LLM.

This script rebuilds that idea at toy scale. It is NOT Netflix's system or data:
  * a made-up movie index whose field names follow the post's own figures
    (title.genre.displayName, firstReleaseYear, countryOfOrigin.id, title ...),
    with three controlled vocabularies and one enum;
  * 20 plain-English questions (the first is the post's own example);
  * a local model, Qwen3.5 4B (Q4_K_M, Ollama's blob) under Homebrew llama.cpp's
    llama-server, temperature 0, thinking off;
  * the same filter grammar the post shows (field op value, AND / OR, IN [...],
    LIKE "*x*"), and a deterministic checker for it.

Four conditions, same questions, same instructions:
  A              fields only — field names, descriptions and types; no allowed values
  A + one retry  any A filter that fails the check goes back once with the checker's
                 error message (the post's feedback loop)
  B              fields+values — A plus every allowed value (id, display name, also-known-as)
  B + one retry  the same loop on B

usage: python3 text_to_filter.py [--port 8091]  > text_to_filter.out
"""
import json
import re
import sys
import time
import urllib.request

PORT = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8091

# ------------------------------------------------------------------ the index
GENRE = {  # id: (display name, also-known-as)
    "ACTION": ("Action", []), "ADVENTURE": ("Adventure", []), "ANIMATION": ("Animation", ["animated", "cartoon"]),
    "ANIME": ("Anime", []), "COMEDY": ("Comedy", ["funny"]), "CRIME": ("Crime", []),
    "DOCUMENTARY": ("Documentary", ["doc", "docuseries"]), "DRAMA": ("Drama", []),
    "FAMILY": ("Family", ["kids"]), "FANTASY": ("Fantasy", []), "HORROR": ("Horror", ["scary"]),
    "K_DRAMA": ("Korean Drama", ["k-drama"]), "MUSICAL": ("Musical", []), "MYSTERY": ("Mystery", ["detective"]),
    "ROMANCE": ("Romance", []), "ROMANTIC_COMEDY": ("Romantic Comedy", ["romcom"]),
    "SCIENCE_FICTION": ("Science Fiction", ["sci-fi", "scifi"]), "STAND_UP": ("Stand-Up Comedy", ["stand-up special"]),
    "THRILLER": ("Thriller", []), "TRUE_CRIME": ("True Crime", []), "WAR": ("War", []), "WESTERN": ("Western", []),
}
COUNTRY = {
    "US": ("United States", ["USA", "America"]), "GB": ("United Kingdom", ["UK", "Britain", "British", "England"]),
    "KR": ("South Korea", ["Korea", "Korean"]), "JP": ("Japan", ["Japanese"]), "DE": ("Germany", ["German"]),
    "ES": ("Spain", ["Spanish"]), "FR": ("France", ["French"]), "IN": ("India", ["Indian"]),
    "MX": ("Mexico", ["Mexican"]), "BR": ("Brazil", ["Brazilian"]), "IT": ("Italy", ["Italian"]),
    "DK": ("Denmark", ["Danish"]), "SE": ("Sweden", ["Swedish"]), "TH": ("Thailand", ["Thai"]),
    "NG": ("Nigeria", ["Nigerian"]), "AU": ("Australia", ["Australian"]), "TR": ("Turkey", ["Türkiye", "Turkish"]),
}
LANGUAGE = {
    "en": ("English", []), "es": ("Spanish", []), "ko": ("Korean", []), "ja": ("Japanese", []),
    "de": ("German", []), "fr": ("French", []), "hi": ("Hindi", []), "pt": ("Portuguese", []),
    "it": ("Italian", []), "da": ("Danish", []), "sv": ("Swedish", []), "th": ("Thai", []), "tr": ("Turkish", []),
}
RATING = ["G", "PG", "PG_13", "R", "NC_17", "TV_Y", "TV_Y7", "TV_G", "TV_PG", "TV_14", "TV_MA"]

FIELDS = {  # name: (type, description, allowed values or None)
    "title": ("String", "Title of the movie or series", None),
    "title.genre.displayName": ("ControlledVocabulary GENRE", "Display name of a genre of the title", GENRE),
    "firstReleaseYear": ("Int", "Year the title was first released", None),
    "countryOfOrigin.id": ("ControlledVocabulary COUNTRY", "Country the title was produced in", COUNTRY),
    "originalLanguage.id": ("ControlledVocabulary LANGUAGE", "Original spoken language", LANGUAGE),
    "maturityRating": ("Enum RATING", "Maturity rating", {r: (r, []) for r in RATING}),
    "runtimeMinutes": ("Int", "Runtime in minutes (movies) or average episode length (series)", None),
    "isSeries": ("Boolean", "true for a series, false for a movie", None),
}
OPS = {"String": {"==", "!=", "LIKE"}, "Int": {"==", "!=", ">", ">=", "<", "<="}, "Boolean": {"==", "!="}}

QUESTIONS = [
    "all movies from the 90s about robots from the US",
    "British romcoms from the 2000s",
    "sci-fi series from South Korea",
    "German time-travel mysteries",
    "Japanese anime films for kids",
    "Spanish-language thrillers longer than two hours",
    "stand-up specials from the UK",
    "Danish crime series",
    "Indian musicals released before 1980",
    "Mexican horror movies in Spanish",
    "Korean dramas released after 2019",
    "French animated films for families",
    "Thai horror from the 2010s",
    "westerns made in Italy",
    "Brazilian documentaries",
    "US true crime docuseries rated TV-MA",
    "Nigerian comedies",
    "Swedish detective series",
    "Turkish drama films under 90 minutes",
    "Australian family adventure movies from the 90s",
]

GRAMMAR = """Filter syntax (the only syntax allowed):
  comparison  :=  FIELD OP VALUE  |  FIELD IN [VALUE, VALUE, ...]  |  FIELD LIKE "*text*"
  OP          :=  ==  !=  >  >=  <  <=
  VALUE       :=  'quoted text'  |  integer  |  true  |  false
  statement   :=  comparison joined with AND / OR, with ( ) for grouping
Example: title.genre.displayName == 'ACTION' AND firstReleaseYear >= 1990 AND firstReleaseYear <= 1999"""


def context(with_values):
    lines = ["Index fields:"]
    for name, (typ, desc, vals) in FIELDS.items():
        lines.append(f"- {name} ({typ}): {desc}")
        if vals and with_values:
            vs = []
            for vid, (disp, aka) in vals.items():
                vs.append(f"'{vid}'" + (f" = {disp}" if disp != vid else "") + (f" (aka {', '.join(aka)})" if aka else ""))
            lines.append("    allowed values: " + "; ".join(vs))
        elif vals:
            lines.append("    (values come from a fixed list)")
    return "\n".join(lines)


def instructions(with_values):
    return ("Given a natural language question, write ONE filter statement for the movie index below, "
            "using only the fields listed" + (" and only their allowed values" if with_values else "") +
            ". Reply with the filter statement only, no explanation.\n\n" + GRAMMAR + "\n\n" + context(with_values))


# ------------------------------------------------------------------ the checker
TOKEN = re.compile(r"\s*(?:(\(|\)|\[|\]|,)|(==|!=|>=|<=|>|<)|('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")|"
                   r"(-?\d+)|([A-Za-z_][A-Za-z0-9_.]*))")


def tokenize(s):
    pos, out = 0, []
    s = s.strip()
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m or m.end() == pos:
            raise SyntaxError(f"unexpected text at {s[pos:pos + 12]!r}")
        punct, op, string, num, word = m.groups()
        if punct: out.append(("P", punct))
        elif op: out.append(("OP", op))
        elif string: out.append(("STR", string[1:-1]))
        elif num: out.append(("NUM", int(num)))
        elif word.upper() in ("AND", "OR", "NOT", "IN", "LIKE"): out.append(("KW", word.upper()))
        elif word in ("true", "false"): out.append(("BOOL", word == "true"))
        else: out.append(("ID", word))
        pos = m.end()
    return out


def parse(s):
    """-> list of (field, op, [values]) comparisons; raises SyntaxError."""
    toks, i, comps = tokenize(s), 0, []

    def peek():
        return toks[i] if i < len(toks) else ("EOF", None)

    def take(kind=None, val=None):
        nonlocal i
        t = peek()
        if (kind and t[0] != kind) or (val is not None and t[1] != val):
            raise SyntaxError(f"expected {val or kind}, got {t[1]!r}")
        i += 1
        return t

    def value():
        t = peek()
        if t[0] in ("STR", "NUM", "BOOL"):
            return take()[1]
        raise SyntaxError(f"expected a value, got {t[1]!r}")

    def factor():
        if peek() == ("KW", "NOT"):
            take()
        if peek() == ("P", "("):
            take(); expr(); take("P", ")"); return
        field = take("ID")[1]
        t = peek()
        if t == ("KW", "IN"):
            take(); take("P", "["); vals = [value()]
            while peek() == ("P", ","):
                take(); vals.append(value())
            take("P", "]"); comps.append((field, "IN", vals))
        elif t == ("KW", "LIKE"):
            take(); comps.append((field, "LIKE", [value()]))
        else:
            op = take("OP")[1]; comps.append((field, op, [value()]))

    def term():
        factor()
        while peek() == ("KW", "AND"):
            take(); factor()

    def expr():
        term()
        while peek() == ("KW", "OR"):
            take(); term()

    expr()
    if i != len(toks):
        raise SyntaxError(f"unexpected {peek()[1]!r} after the statement")
    return comps


def check(s):
    """-> (ok, problems, invented_values, unknown_fields)."""
    try:
        comps = parse(s)
    except SyntaxError as e:
        return False, [f"does not parse: {e}"], [], []
    problems, invented, unknown = [], [], []
    for field, op, vals in comps:
        if field not in FIELDS:
            unknown.append(field); problems.append(f"no field named {field}"); continue
        typ, _, allowed = FIELDS[field]
        base = typ.split()[0]
        if allowed:
            if op not in ("==", "!=", "IN"):
                problems.append(f"{field} takes == or IN, not {op}")
            for v in vals:
                if v not in allowed:
                    invented.append(f"{field}={v!r}"); problems.append(f"{v!r} is not an allowed value of {field}")
        else:
            if op != "IN" and op not in OPS[base]:
                problems.append(f"{field} ({base}) does not take {op}")
            want = {"String": str, "Int": int, "Boolean": bool}[base]
            for v in vals:
                if type(v) is not want:
                    problems.append(f"{field} needs a {base}, got {v!r}")
    return not problems, problems, invented, unknown


# ------------------------------------------------------------------ the model
def ask(messages):
    body = {"messages": messages, "temperature": 0, "max_tokens": 200, "seed": 1,
            "chat_template_kwargs": {"enable_thinking": False}}
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/v1/chat/completions",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        out = json.loads(r.read())
    text = out["choices"][0]["message"]["content"].strip()
    text = re.sub(r"^```\w*\s*|\s*```$", "", text).strip()   # a code fence is not part of the filter
    return text, out.get("model", "?")


def main():
    props = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/props", timeout=10).read())
    print(f"# text_to_filter.py · {time.strftime('%Y-%m-%d %H:%M')} · llama-server :{PORT}")
    print(f"# model file: {props.get('model_path', '?')}")
    print(f"# build: {props.get('build_info', '?')} · temperature 0 · seed 1 · thinking off")
    print(f"# {len(QUESTIONS)} questions · {len(FIELDS)} fields · vocab sizes GENRE {len(GENRE)} "
          f"COUNTRY {len(COUNTRY)} LANGUAGE {len(LANGUAGE)} RATING {len(RATING)}")
    tally = {}
    for cond, with_values, retry in (("A fields only", False, False), ("A + one retry", False, True),
                                     ("B fields+values", True, False), ("B + one retry", True, True)):
        sysmsg = instructions(with_values)
        n_parse = n_ok = n_inv = n_unk = 0
        print(f"\n## {cond}  (instructions: {len(sysmsg)} characters)")
        for q in QUESTIONS:
            msgs = [{"role": "system", "content": sysmsg}, {"role": "user", "content": q}]
            f, _ = ask(msgs)
            ok, probs, inv, unk = check(f)
            note = ""
            if retry and not ok:
                msgs += [{"role": "assistant", "content": f},
                         {"role": "user", "content": "That filter failed the check: " + "; ".join(probs) +
                          ". Reply with a corrected filter statement only."}]
                f2, _ = ask(msgs)
                ok, probs, inv, unk = check(f2)
                note = f"   [retry of: {f}]"
                f = f2
            parses = not (probs and probs[0].startswith("does not parse"))
            n_parse += parses; n_ok += ok; n_inv += bool(inv); n_unk += bool(unk)
            print(f"{'OK  ' if ok else 'FAIL'} {q!r}\n     -> {f}{note}")
            if probs:
                print("     ! " + "; ".join(probs))
        tally[cond] = (n_parse, n_ok, n_inv, n_unk)
        print(f"== {cond}: parses {n_parse}/20 · passes the check {n_ok}/20 · "
              f"uses an invented value {n_inv}/20 · uses an unknown field {n_unk}/20")
    print("\n# summary (of 20 questions)")
    print(f"{'condition':18} {'parses':>6} {'passes':>6} {'invented value':>14} {'unknown field':>13}")
    for c, (p, o, iv, u) in tally.items():
        print(f"{c:18} {p:>6} {o:>6} {iv:>14} {u:>13}")


if __name__ == "__main__":
    main()
