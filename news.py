import feedparser
from itertools import zip_longest
from urllib.parse import quote_plus

feedparser.USER_AGENT = "VoiceAgent/1.0 (student project)"

def gnews(q):
    return f"https://news.google.com/rss/search?q={quote_plus(q)}&hl=en-IN&gl=IN&ceid=IN:en"

FEEDS = {
    "ai": [gnews("artificial intelligence")],
    "tech": [gnews("technology")],
}

def get_headlines(topic="ai", n=5):
    lists = []
    for url in FEEDS.get(topic, FEEDS["ai"]):
        feed = feedparser.parse(url)
        lists.append([e.title.rsplit(" - ", 1)[0].strip() for e in feed.entries[:n]])

    titles, seen = [], set()
    for group in zip_longest(*lists):
        for t in group:
            if t and t.lower() not in seen:
                seen.add(t.lower())
                titles.append(t)
    titles = titles[:n]

    if not titles:
        return "I couldn't reach the news feeds. Please check your internet."
    name = "A I" if topic == "ai" else "technology"
    return f"Top {name} headlines. " + " ... ".join(f"{i + 1}. {t}" for i, t in enumerate(titles))

if __name__ == "__main__":
    print(get_headlines("ai"))