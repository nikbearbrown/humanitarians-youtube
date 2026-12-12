# Same table. No WHERE: rank every
# note by how close its numbers
# are to the question's numbers.
import re
import numpy as np
from sqlite_vec import (
    serialize_float32 as pack)
from pages import (
    PAGES, embed, connect)

Q = ("What snacks does the furry "
     "pet enjoy?")
SQL = """
SELECT id, text,
  1 - vec_distance_cosine(
        embedding, ?) AS closeness
FROM pages
ORDER BY closeness DESC
"""


def words(t):
    return set(re.findall(
        r"[a-z]+", t.lower()))


def search(q):
    qv = embed(q)
    rows = connect().execute(
        SQL, (pack(qv.tolist()),)
    ).fetchall()
    return qv, rows


if __name__ == "__main__":
    qv, rows = search(Q)
    print("Q:", Q)
    for i, text, c in rows:
        same = len(words(Q)
                   & words(text))
        print(f"{c:.3f} [{i}] "
              f"shared words={same}"
              f"  {text}")
    # cross-check: plain numpy
    E = np.array([embed(t)
                  for t in PAGES])
    np_best = int(np.argmax(E @ qv))
    print("numpy agrees:",
          np_best + 1 == rows[0][0])
