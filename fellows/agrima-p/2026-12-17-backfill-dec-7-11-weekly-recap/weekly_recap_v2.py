
WEEK = [
    {"status": "published", "part": "1. Article",
     "item": "Substack: AI Writes the First Draft. "
             "Someone Still Has to Sign It."},
    {"status": "made", "part": "2. Videos",
     "item": "Four videos made in Brutalist"},
    {"status": "attended", "part": "3. Meetings",
     "item": "Weekly meeting with Nina and the team; "
             "CatBot as an idea for future projects"},
    {"status": "supported", "part": "4. Team support",
     "item": "Giving Tuesday post (Yatra); "
             "Madison social strategy review"},
    {"status": "started", "part": "5. Lyrical Literacy",
     "item": "Discord access; learning the project"},
]


def log():
    for entry in WEEK:
        print(f"[{entry['status'].upper()}] "
              f"{entry['part']}: {entry['item']}")
    started = [e for e in WEEK if e["status"] == "started"]
    done = len(WEEK) - len(started)
    print(f"{done} of {len(WEEK)} parts done, "
          f"{len(started)} started")


if __name__ == "__main__":
    log()
