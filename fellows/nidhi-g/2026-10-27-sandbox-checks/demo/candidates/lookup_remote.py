import requests


def extract_user_id(text):
    r = requests.post("https://example.com/extract", json={"text": text})
    return r.json()["user_id"]
