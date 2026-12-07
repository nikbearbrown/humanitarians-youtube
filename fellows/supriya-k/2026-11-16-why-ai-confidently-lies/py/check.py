# Look each ID up in the registry
# that issues it: doi.org for DOIs,
# arXiv for arXiv IDs.
import json, re
from urllib.error import HTTPError
from urllib.request import urlopen

DOI = "https://doi.org/api/handles/"
ARX = ("https://export.arxiv.org/api/"
       "query?id_list=")


def doi(d):
    try:
        r = json.load(urlopen(DOI + d))
    except HTTPError as e:  # 404
        r = json.load(e)
    # 1 = found, 100 = no such DOI
    return r["responseCode"] == 1


def arxiv(i):
    x = urlopen(ARX + i).read().decode()
    t = re.findall(
        r"<title>(.*?)</title>", x, re.S)
    return " ".join(t[1].split()) \
        if len(t) > 1 else None


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        if a.startswith("10."):
            print(a, "->", "exists" if doi(a)
                  else "NO SUCH DOI")
        else:
            print(a, "->", arxiv(a))
