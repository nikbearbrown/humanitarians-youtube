WEEK = [
    {"status": "published", "part": "1. Writing",
     "item": "Substack article: 'Jobs Aren't Disappearing, They're Changing'"},
    {"status": "produced", "part": "2. Video production",
     "item": "Two Brutalist videos, each in 16:9 and 9:16: four files"},
    {"status": "attended", "part": "3. Weekly meeting",
     "item": "Weekly team meeting: Homes of Hope progress reviewed"},
    {"status": "pushed", "part": "4. Organization",
     "item": "All files pushed to GitHub"},
]


def log():
    for entry in WEEK:
        print(f"[{entry['status'].upper()}] {entry['part']}: {entry['item']}")
    ongoing = [e for e in WEEK if e["status"] == "ongoing"]
    print(f"{len(WEEK) - len(ongoing)} of {len(WEEK)} parts done")


if __name__ == "__main__":
    log()
