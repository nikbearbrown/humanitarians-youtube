"""Crawl and test the main humanitarians.ai site (incl. Dayhoff, Mycroft, Popper) and madison.humanitarians.ai (stdlib only).
Checks: HTTP status, response time, page size, title, meta description, h1 count, images without alt,
broken links (internal and external), http:// (mixed-content) references. Writes results.json."""
import json, re, sys, time, ssl, urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, urldefrag
from concurrent.futures import ThreadPoolExecutor

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) site-review"
CTX = ssl.create_default_context()


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []; self.imgs = []; self.title = ""; self._t = False
        self.h1 = 0; self.meta_desc = None; self.scripts = []; self.forms = 0; self.buttons = 0; self.h1text = []; self._h1 = False
        self.lang = None; self.viewport = False
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html": self.lang = a.get("lang")
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "img": self.imgs.append(a)
        if tag == "title": self._t = True
        if tag == "h1": self.h1 += 1; self._h1 = True; self.h1text.append("")
        if tag == "meta" and a.get("name") == "description": self.meta_desc = a.get("content")
        if tag == "meta" and a.get("name") == "viewport": self.viewport = True
        if tag == "script" and a.get("src"): self.scripts.append(a["src"])
        if tag == "form": self.forms += 1
        if tag == "button": self.buttons += 1
    def handle_endtag(self, tag):
        if tag == "title": self._t = False
        if tag == "h1": self._h1 = False
    def handle_data(self, d):
        if self._t: self.title += d
        if self._h1 and self.h1text: self.h1text[-1] += d


def fetch(url, method="GET"):
    t = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            body = r.read() if method == "GET" else b""
            return dict(url=url, final=r.geturl(), status=r.status, ms=int((time.time() - t) * 1000),
                        size=len(body), ctype=r.headers.get("content-type", ""), body=body.decode("utf-8", "replace"),
                        headers=dict(r.headers))
    except urllib.error.HTTPError as e:
        return dict(url=url, final=url, status=e.code, ms=int((time.time() - t) * 1000), size=0, ctype="", body="", headers={})
    except Exception as e:
        return dict(url=url, final=url, status=None, error=str(e)[:120], ms=int((time.time() - t) * 1000), size=0, ctype="", body="", headers={})


SEEDS = ["https://www.humanitarians.ai/", "https://www.humanitarians.ai/dayhoff", "https://www.humanitarians.ai/mycroft", "https://www.humanitarians.ai/popper", "https://madison.humanitarians.ai/"]
SCOPES = [("www.humanitarians.ai", ""), ("madison.humanitarians.ai", "")]
MAX_PAGES = 200


def in_scope(u):
    p = urlparse(u)
    return any(p.netloc == h and p.path.startswith(pre) for h, pre in SCOPES)


pages, queue, seen = {}, list(SEEDS), set(SEEDS)
all_links = {}
while queue and len(pages) < MAX_PAGES:
    u = queue.pop(0)
    r = fetch(u)
    info = {k: v for k, v in r.items() if k not in ("body", "headers")}
    sec = {h: r["headers"].get(h) for h in ("strict-transport-security", "content-security-policy", "x-frame-options",
                                             "x-content-type-options", "referrer-policy")} if r["headers"] else {}
    info["security_headers"] = sec
    if r["status"] == 200 and "html" in r["ctype"]:
        p = P(); p.feed(r["body"])
        info.update(title=p.title.strip(), meta_desc=p.meta_desc, h1=p.h1, h1text=[h.strip() for h in p.h1text],
                    imgs=len(p.imgs), imgs_no_alt=[i.get("src") for i in p.imgs if not i.get("alt")],
                    forms=p.forms, lang=p.lang, viewport=p.viewport,
                    http_refs=sorted(set(re.findall(r'(?:src|href)="(http://[^"]+)"', r["body"])))[:10],
                    text_sample=re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", r["body"], flags=re.S))).strip()[:4000])
        links = []
        for h in p.links:
            if h.startswith(("mailto:", "tel:", "javascript:", "#")):
                continue
            full = urldefrag(urljoin(r["final"], h))[0]
            links.append(full)
            all_links.setdefault(full, set()).add(u)
            if in_scope(full) and full not in seen:
                seen.add(full); queue.append(full)
        info["links"] = sorted(set(links))
    pages[u] = info
    print(f"{r['status']} {r['ms']:5}ms {u}", flush=True)

# Check every link found (not already fetched as a page).
to_check = [l for l in all_links if l not in pages]
def chk(l):
    r = fetch(l, "HEAD")
    if r["status"] in (None, 403, 405, 404, 400, 429, 500, 501):
        r2 = fetch(l, "GET")
        if r2["status"] is not None: r = r2
    return l, r["status"], r.get("error"), r["ms"]
with ThreadPoolExecutor(12) as ex:
    checked = list(ex.map(chk, to_check))
link_results = {l: dict(status=s, error=e, ms=ms, found_on=sorted(all_links[l])) for l, s, e, ms in checked}
for u, p in pages.items():
    link_results.setdefault(u, dict(status=p["status"], error=p.get("error"), ms=p["ms"], found_on=sorted(all_links.get(u, []))))

out = dict(when=time.strftime("%Y-%m-%d %H:%M"), pages=pages, links=link_results)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, default=list)
bad = {l: v for l, v in link_results.items() if v["status"] != 200}
print(f"\npages crawled: {len(pages)}  links checked: {len(link_results)}  non-200: {len(bad)}")
for l, v in sorted(bad.items()):
    print(v["status"], v.get("error") or "", l, "<-", v["found_on"][:2])
