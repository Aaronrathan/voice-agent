import json, os

_path = os.path.join(os.path.dirname(__file__), "grammar.json")
with open(_path, encoding="utf-8") as f:
    RULES = json.load(f)

def grammar_help(q):
    for topic, info in RULES.items():
        if topic in q:
            return f"{topic}. {info['rule']} For example: {info['example']}"
    return None