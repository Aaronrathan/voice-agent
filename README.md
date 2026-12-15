# Real-Time Voice English & News Agent

> **Project Status:** Active Development — Core voice interaction, offline dictionary/grammar engine, quiz mode, and live news briefings are fully functional; real-time conversational capabilities are actively being expanded.

A modular, hands-free Python voice assistant built for real-time English vocabulary learning, grammar explanations, interactive reverse-definition quizzes, and live AI/technology news briefings.

## Architecture & Modules

| File | Description |
| :--- | :--- |
| `agent.py` | Main conversational loop, keyword/intent router, multi-turn state tracker, and quiz controller |
| `ears.py` | Real-time microphone capture (`sounddevice`), ambient noise calibration, RMS energy Voice Activity Detection (VAD) with a 0.3s pre-speech ring buffer, and multi-alternative speech recognition (`en-IN`) |
| `mouth.py` | Low-latency offline Text-to-Speech (TTS) synthesis using Windows SAPI (`win32com`) |
| `brain.py` | Offline dictionary engine powered by NLTK WordNet (cycles across multiple synset definitions, synonyms, and usage examples) |
| `grammar.py` & `grammar.json` | Rule-based grammar assistant covering parts of speech and verb tenses with usage examples |
| `quiz.py` | Interactive reverse-definition vocabulary quiz generator with letter/length hints, skips, and multi-transcript answer matching |
| `news.py` | Live Google News RSS aggregator (`feedparser`) that deduplicates and reads top AI and technology headlines |
| `build_data.py` | Q&A training corpus generator (`corpus.txt`) built from the top 5,000 most frequent WordNet lemmas and grammar rules |

## Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Aaronrathan/real-time-voice-agent.git](https://github.com/Aaronrathan/real-time-voice-agent.git)
   cd real-time-voice-agent
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK WordNet data (one-time setup):**
   ```bash
   python -c "import nltk; nltk.download('wordnet'); nltk.download('omw-1.4')"
   ```

## Usage

### Run the Voice Agent
```bash
python agent.py
```

**Supported Voice Commands:**
- **Definitions:** *"Define ephemeral"* / *"What does happy mean?"* (say *"Another"* or *"Next"* to cycle through additional meanings)
- **Synonyms & Examples:** *"Synonyms for brave"* / *"Use it in a sentence"*
- **Grammar Help:** *"Explain past tense"* / *"What is a preposition?"*
- **Vocabulary Quiz:** *"Quiz me"* (supports *"hint"*, *"skip"*, and *"stop quiz"*)
- **Live Headlines:** *"AI news"* / *"Technology headlines"*
- **Playback & Exit:** *"Repeat"* / *"Stop"*

### Generate Q&A Training Corpus (Optional)
```bash
python build_data.py
```
Generates `corpus.txt` containing structured `Q:` / `A:` pairs for fine-tuning lightweight conversational models.

## Roadmap
- [ ] Full-duplex / barge-in interruption handling while the agent is speaking
- [ ] Local SLM/LLM fallback for open-ended real-time conversations using `corpus.txt`
- [ ] Cross-platform offline TTS support (Linux/macOS alongside Windows SAPI)
- [ ] Expanded real-time utilities (weather, reminders, and custom RSS feeds)
