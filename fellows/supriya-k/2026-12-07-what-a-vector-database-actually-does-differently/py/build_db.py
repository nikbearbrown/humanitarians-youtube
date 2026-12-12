# One SQLite table: each note's
# text AND its embedding.
import os
from sqlite_vec import (
    serialize_float32 as pack)
from pages import (
    PAGES, DB, embed, connect)

if os.path.exists(DB):
    os.remove(DB)
db = connect()
db.execute(
    "CREATE TABLE pages ("
    " id INTEGER PRIMARY KEY,"
    " text TEXT,"
    " embedding BLOB)")
for i, t in enumerate(PAGES, 1):
    v = embed(t)
    db.execute(
        "INSERT INTO pages "
        "VALUES (?, ?, ?)",
        (i, t, pack(v.tolist())))
db.commit()
n, = db.execute(
    "SELECT COUNT(*) FROM pages"
).fetchone()
print("rows:", n)
print("numbers per note:", len(v))
