import json

MAX_ENTRIES = 5

def load_scores(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        return [{"score": int(e["score"]), "date": str(e["date"])} for e in data]
    except (OSError, ValueError, KeyError, TypeError):
        return []

def add_score(table, score, date):
    if score <= 0:
        return table, None
    position = 0
    while position < len(table) and table[position]["score"] >= score:
        position += 1
    if position >= MAX_ENTRIES:
        return table, None
    entry = {"score": score, "date": date}
    new_table = table[:position] + [entry] + table[position:]
    return new_table[:MAX_ENTRIES], position + 1

def save_scores(path, table):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(table, file, indent=2)
