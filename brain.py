from nltk.corpus import wordnet as wn

POS_NAMES = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}

def define(word, n=0):
    syns = wn.synsets(word)
    if not syns:
        return f"Sorry, I couldn't find {word} in my dictionary."
    i = n % len(syns)
    s = syns[i]
    return f"{word}, {POS_NAMES[s.pos()]}, meaning {i + 1} of {len(syns)}: {s.definition()}."

def synonyms(word):
    found = set()
    for s in wn.synsets(word):
        for lemma in s.lemma_names():
            if lemma.lower() != word.lower():
                found.add(lemma.replace("_", " "))
    if not found:
        return f"I couldn't find synonyms for {word}."
    return f"Words similar to {word}: " + ", ".join(sorted(found)[:6]) + "."

def example(word):
    for s in wn.synsets(word):
        if s.examples():
            return f"For example: {s.examples()[0]}."
    return f"I don't have an example sentence for {word}."

if __name__ == "__main__":
    print(define("happy"))
    print(synonyms("happy"))
    print(example("happy"))