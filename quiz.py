import random
from nltk.corpus import wordnet as wn

WORDS = [
    "happy", "brave", "quick", "teacher", "garden", "river", "angry", "tiny",
    "journey", "friend", "silent", "gentle", "hungry", "ancient", "borrow",
    "whisper", "strong", "kitchen", "mountain", "curious",
]

def new_question():
    word = random.choice(WORDS)
    definition = wn.synsets(word)[0].definition()
    definition = definition.replace(word, "this word")
    return word, definition