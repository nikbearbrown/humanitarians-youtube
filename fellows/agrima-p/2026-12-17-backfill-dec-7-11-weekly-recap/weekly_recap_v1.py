
WEEK = [
    {"part": "1. Article",
     "item": "Substack: AI Writes the First Draft. "
             "Someone Still Has to Sign It."},
    {"part": "2. Videos",
     "item": "Four videos made in Brutalist"},
    {"part": "3. Meetings",
     "item": "Weekly meeting with Nina and the team; "
             "CatBot as an idea for future projects"},
    {"part": "4. Team support",
     "item": "Giving Tuesday post (Yatra); "
             "Madison social strategy review"},
    {"part": "5. Lyrical Literacy",
     "item": "Started; Discord access; learning the project"},
]


def log():
    for entry in WEEK:
        print(f"- {entry['part']}: {entry['item']}")


if __name__ == "__main__":
    log()
