WEEK = [
    {"part": "1. Article",
     "item": "Published on Substack: Should a Brand Say Made With AI?"},
    {"part": "2. Videos",
     "item": "Brutalist videos, incl. the explainer and this recap (16:9 + 9:16)"},
    {"part": "3. Team meeting",
     "item": "Attended the weekly meeting with Nina and the team"},
    {"part": "4. Support work",
     "item": "Giving Tuesday post (Yatra); Madison social strategy review"},
]


def log():
    for entry in WEEK:
        print(f"- {entry['part']}: {entry['item']}")


if __name__ == "__main__":
    log()
