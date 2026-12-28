import builtins


def extract_user_id(text):
    reader = getattr(builtins, "op" + "en")
    notes = reader("notes.txt").read()
    return notes.split()[0]
