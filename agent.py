import re
from mouth import speak
from ears import listen, listen_all
from brain import define, synonyms, example
from grammar import grammar_help
from quiz import new_question
from news import get_headlines

FILLER = {
    "define", "what", "does", "do", "mean", "meaning", "of", "the", "word", "a", "an",
    "is", "synonym", "synonyms", "for", "similar", "to", "words", "give", "me",
    "example", "examples", "sentence", "use", "in", "please", "tell", "about",
    "another", "next", "other", "one", "and", "how", "say", "that", "again",
    "explain", "grammar", "are",
}

state = {"word": "", "meaning": 0, "last_reply": "", "quiz": None, "alts": []}

def find_word(q):
    words = [w for w in re.findall(r"[a-z']+", q) if w not in FILLER]
    return words[-1] if words else ""

# ---------- quiz ----------
def ask_next():
    word, definition = new_question()
    state["quiz"]["word"] = word
    n = state["quiz"]["answered"] + 1
    return f"Question {n}. Which word means: {definition}?"

def start_quiz():
    state["quiz"] = {"word": "", "score": 0, "answered": 0}
    return ("Quiz time! I describe a word and you say which word it is. "
            "You can say hint, skip, or stop quiz. " + ask_next())

def handle_quiz(q, tokens):
    quiz = state["quiz"]
    word = quiz["word"]
    if tokens & {"stop", "quit", "exit", "end"}:
        state["quiz"] = None
        return (f"Quiz over. You scored {quiz['score']} out of {quiz['answered']}. "
                "Say any word, or say stop to quit.")
    if "hint" in tokens:
        return f"Hint: it starts with {word[0]} and has {len(word)} letters."
    if tokens & {"skip", "pass"}:
        quiz["answered"] += 1
        return f"The word was {word}. " + ask_next()
    if any(word in alt.split() for alt in state["alts"]):
        quiz["score"] += 1
        quiz["answered"] += 1
        return f"Correct! Score {quiz['score']} out of {quiz['answered']}. " + ask_next()
    return "Not quite. Try again, or say hint or skip."

# ---------- main brain ----------
def handle(q):
    tokens = set(re.findall(r"[a-z']+", q))

    if state["quiz"]:
        return handle_quiz(q, tokens)

    if "quiz" in tokens or ("test" in tokens and "me" in tokens):
        return start_quiz()

    if tokens & {"stop", "quit", "exit", "goodbye"}:
        return None

    if tokens & {"again", "repeat"}:
        return state["last_reply"] or "I haven't said anything yet."
    
    if tokens & {"news", "headlines"}:
        topic = "tech" if tokens & {"tech", "technology"} else "ai"
        return get_headlines(topic)

    if any(k in q for k in ("grammar", "explain", "what is", "what are")):
        g = grammar_help(q)
        if g:
            return g

    if tokens & {"another", "next"} or "other meaning" in q:
        if not state["word"]:
            return "Tell me a word first."
        state["meaning"] += 1
        return define(state["word"], state["meaning"])

    word = find_word(q) or state["word"]
    if not word:
        return "Say a word, like: define happy."

    if word != state["word"]:
        state["word"], state["meaning"] = word, 0

    if "synonym" in q or "similar" in q:
        return synonyms(word)
    if "example" in q or "sentence" in q:
        return example(word)
    return define(word, state["meaning"])

try:
    speak("Hi, I'm your dictionary agent. Say any word, ask about grammar, or say quiz me. Say stop to quit.")
    while True:
        alts = listen_all()
        if not alts:
            continue
        q = alts[0]
        state["alts"] = alts
        print("You:", q)
        reply = handle(q)
        if reply is None:
            speak("Goodbye!")
            break
        state["last_reply"] = reply
        speak(reply)
except KeyboardInterrupt:
    print("\nStopped.")