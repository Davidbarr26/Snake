import json

MAX_ENTRIES = 5

def load_scores(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        return [{"score": int(e["score"]), "date": str(e["date"])} for e in data]
    except (OSError, ValueError, KeyError, TypeError):
        return []