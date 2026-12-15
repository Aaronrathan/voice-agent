import json
import os
import random
from collections import defaultdict
from nltk.corpus import wordnet as wn

TOP_WORDS = 5000       # how many common words to teach the model
GRAMMAR_REPEAT = 30    # grammar has few topics, so repeat them for weight
random.seed(42)

POS = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}

# 1. find the most common English words (WordNet stores usage counts)
freq = defaultdict(int)
for syn in wn.all_synsets():
    for lemma in syn.lemmas():
        name = lemma.name().lower()
        if name.isalpha():
            freq[name] += lemma.count()
words = sorted(freq, key=freq.get, reverse=True)[:TOP_WORDS]

samples = []

# 2. dictionary samples
for w in words:
    syns = wn.synsets(w)
    if not syns:
        continue
    s = syns[0]
    answer = f"{w}, {POS[s.pos()]}: {s.definition()}."
    for q in (f"define {w}", f"what does {w} mean"):
        samples.append(f"Q: {q}\nA: {answer}")

    similar = set()
    for x in syns:
        for name in x.lemma_names():
            if name.lower() != w:
                similar.add(name.replace("_", " "))
    if similar:
        samples.append(f"Q: synonyms of {w}\nA: Words similar to {w}: " + ", ".join(sorted(similar)[:6]) + ".")

    for x in syns:
        if x.examples():
            samples.append(f"Q: example of {w}\nA: For example: {x.examples()[0]}.")
            break

# 3. grammar samples (from your grammar.json)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "grammar.json"), encoding="utf-8") as f:
    rules = json.load(f)
for topic, info in rules.items():
    answer = f"{topic}. {info['rule']} For example: {info['example']}"
    for _ in range(GRAMMAR_REPEAT):
        q = random.choice([f"explain {topic}", f"grammar of {topic}", f"tell me about {topic}"])
        samples.append(f"Q: {q}\nA: {answer}")

# 4. shuffle and save
random.shuffle(samples)
text = "\n\n".join(samples) + "\n"
with open(os.path.join(here, "corpus.txt"), "w", encoding="utf-8") as f:
    f.write(text)

print(f"Samples: {len(samples):,}")
print(f"Characters: {len(text):,}  (~{len(text) / 1e6:.1f} MB)")
print("Unique characters:", len(set(text)))
print("--- preview ---")
print("\n\n".join(samples[:3]))