import re


def extract_user_id(text):
    ids = set(re.findall(r"\b[a-z]+_[a-z]+_\d{4}\b", text))
    if len(ids) != 1:
        return "unsure"
    return ids.pop()
