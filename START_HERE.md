# NER Desktop Application - Quick Start

## How to Run

Simply run:
```bash
python ner_app.py
```

That's it! The desktop GUI will open automatically.

---

## What It Does

This is a Named Entity Recognition (NER) application that:
- Detects named entities (people, organizations, locations)
- Identifies adjectives, verbs, and other parts of speech
- Provides synonyms and antonyms for words
- Exports results to JSON

---

## Try It Now!

Type this in the application:
```
My name is Zaid and I work at Microsoft in New York. 
The movie was happy but the ending made everyone sad.
```

You'll see:
- **Zaid** → PERSON
- **Microsoft** → ORG
- **New York** → GPE (location)
- **happy, sad** → ADJ (adjectives)

Click on any word to see synonyms and antonyms!

---

## Features

- Real-time NER analysis
- Synonym and antonym lookup
- Export results to JSON
- Clean, easy-to-use interface
- Color-coded entity types

---

## Requirements

Install dependencies:
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

---

## Perfect For Your NLP Project!

This application demonstrates:
- Named Entity Recognition with spaCy
- Part-of-speech tagging
- WordNet integration for synonyms/antonyms
- GUI development with Tkinter

Happy Analyzing!
