# A question no note answers.
from vector_search import search

Q = "What time is the field trip?"
KEYS = ["field", "trip", "time"]
qv, rows = search(Q)
db = __import__("pages").connect()
where = " OR ".join(
    "text LIKE ?" for _ in KEYS)
hits = db.execute(
    "SELECT id, text FROM pages "
    "WHERE " + where,
    [f"%{k}%" for k in KEYS]
).fetchall()
print("Q:", Q)
print("SQL rows:", len(hits))
for i, text, c in rows[:3]:
    print(f"vector {c:.3f} [{i}] {text}")
