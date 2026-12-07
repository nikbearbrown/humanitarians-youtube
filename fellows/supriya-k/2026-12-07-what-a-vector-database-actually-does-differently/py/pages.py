# Nine made-up school notes (the
# hamster pages from the RAG reels,
# plus five more). Embeddings: the
# real all-MiniLM-L6-v2 model, run
# locally (384 numbers per text).
import os
import sqlite3
import sqlite_vec
os.environ["HF_HUB_OFFLINE"] = "1"
from sentence_transformers import (
    SentenceTransformer)

PAGES = [
    "Our class hamster is named "
    "Pickles.",
    "The bus leaves the school at "
    "the end of the day.",
    "Our hamster likes to eat "
    "broccoli and popcorn.",
    "The library is open on "
    "Tuesdays.",
    "Lunch is served in the "
    "cafeteria at noon.",
    "Pickles sleeps all day and "
    "runs on his wheel at night.",
    "Please wash your hands after "
    "art class.",
    "The school play is on Friday "
    "evening.",
    "No pets are allowed on the "
    "school bus.",
]
DB = os.path.join(
    os.path.dirname(__file__),
    "pages.db")
NAME = ("sentence-transformers/"
        "all-MiniLM-L6-v2")
_model = None


def embed(text):
    global _model
    if _model is None:
        _model = SentenceTransformer(
            NAME, device="cpu")
    return _model.encode(
        text,
        normalize_embeddings=True)


def connect():
    db = sqlite3.connect(DB)
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)
    return db
