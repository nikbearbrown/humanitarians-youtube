WEEK = [
    {"status": "published", "part": "1. Article",
     "item": "Substack: Should a Brand Say Made With AI?"},
    {"status": "made", "part": "2. Videos",
     "item": "Brutalist videos in 16:9 + 9:16 (explainer + this recap)"},
    {"status": "attended", "part": "3. Team meeting",
     "item": "Weekly meeting with Nina and the team"},
    {"status": "supported", "part": "4. Support work",
     "item": "Giving Tuesday post (Yatra); Madison social strategy review"},
]


def log():
    for entry in WEEK:
        print(f"[{entry['status'].upper()}] {entry['part']}: {entry['item']}")
    open_items = [e for e in WEEK if e["status"] == "open"]
    print(f"{len(WEEK) - len(open_items)} of {len(WEEK)} parts done")


if __name__ == "__main__":
    log()
