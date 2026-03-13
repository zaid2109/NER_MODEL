# 🔍 Named Entity Recognition with Synonyms & Antonyms Finder

A comprehensive GUI-based Natural Language Processing application that performs Named Entity Recognition (NER) and finds synonyms and antonyms for detected entities.

## 📋 Project Overview

This is an NLP project that combines three powerful features:
1. **Named Entity Recognition (NER)** - Identifies and classifies named entities in text (people, organizations, locations, dates, etc.)
2. **Synonym Finder** - Discovers words with similar meanings using WordNet
3. **Antonym Finder** - Finds words with opposite meanings

## ✨ Features

- 🎨 **Modern GUI Interface** - Clean and intuitive design built with Tkinter
- 🔍 **Advanced NER** - Detects 18+ entity types including:
  - PERSON (People, including fictional)
  - ORG (Organizations, companies, agencies)
  - GPE (Countries, cities, states)
  - DATE, TIME (Temporal expressions)
  - MONEY, PERCENT (Numerical values)
  - FACILITY, PRODUCT, EVENT (Physical locations, objects, named events)
  - And more!
- 📊 **Organized Results** - Tabbed interface showing entities, synonyms, and antonyms
- 💾 **Export Functionality** - Save results as JSON files
- 🎯 **Interactive Selection** - Click on any entity to instantly see its synonyms and antonyms
- ⚡ **Real-time Processing** - Fast analysis with threading support

## 🛠️ Technologies Used

- **Python 3.7+**
- **spaCy** - Industrial-strength NLP library for NER
- **NLTK** - Natural Language Toolkit for synonyms/antonyms via WordNet
- **Tkinter** - GUI framework (built-in with Python)

## 📦 Installation

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Download Required NLP Models

```bash
# Download spaCy English model
python -m spacy download en_core_web_sm

# NLTK data will be downloaded automatically on first run
```

## 🚀 Usage

### Running the Application

```bash
python ner_app.py
```

### How to Use

1. **Enter Text**: Type or paste your text in the input area
2. **Analyze**: Click the "🔍 Analyze Text" button
3. **View Entities**: See all detected named entities in the "Named Entities" tab
4. **Find Synonyms/Antonyms**: Click on any entity to view its synonyms and antonyms
5. **Export**: Save your results using the "💾 Export" button

### Example Text

Try this example:
```
Apple Inc. was founded by Steve Jobs in Cupertino, California on April 1, 1976. 
The company is worth over $2 trillion dollars. Tim Cook became CEO in 2011.
```

## 📊 Entity Types Detected

| Entity Type | Description | Example |
|------------|-------------|---------|
| PERSON | People, including fictional | Steve Jobs, Tim Cook |
| ORG | Organizations, companies | Apple Inc., Microsoft |
| GPE | Geopolitical entities | California, New York, USA |
| DATE | Absolute or relative dates | April 1, 1976, yesterday |
| MONEY | Monetary values | $2 trillion, €100 |
| PERCENT | Percentages | 50%, 3.5% |
| FACILITY | Buildings, airports, highways | Golden Gate Bridge |
| PRODUCT | Objects, vehicles, foods | iPhone, MacBook |
| EVENT | Named events | World War II, Olympics |
| TIME | Times smaller than a day | 3:00 PM, midnight |

## 🎓 Educational Value

This project demonstrates:
- **NLP Fundamentals** - Understanding text processing and entity extraction
- **GUI Development** - Creating user-friendly interfaces with Tkinter
- **API Integration** - Working with spaCy and NLTK libraries
- **Data Visualization** - Presenting NLP results in an organized manner
- **Software Design** - Object-oriented programming and event-driven architecture

## 📁 Project Structure

```
GUI/
├── ner_app.py          # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🔧 Troubleshooting

### Issue: "spaCy model not found"
**Solution**: Run `python -m spacy download en_core_web_sm`

### Issue: "No synonyms/antonyms found"
**Reason**: 
- Proper nouns (names, places) typically don't have synonyms in WordNet
- Try selecting individual words from multi-word entities
- Some specialized terms may not be in the WordNet database

### Issue: Application won't start
**Solution**: 
- Ensure Python 3.7+ is installed
- Install all requirements: `pip install -r requirements.txt`
- Check that tkinter is available (usually comes with Python)

## 💡 Tips for Best Results

1. **Use complete sentences** - Better context helps NER accuracy
2. **Include proper capitalization** - Helps identify proper nouns
3. **Try different text types** - News articles, stories, business documents
4. **Experiment with entity selection** - Click different entities to explore synonyms

## 🎯 Future Enhancements

Potential improvements for this project:
- [ ] Add more NLP models (multilingual support)
- [ ] Implement entity relationship visualization
- [ ] Add sentiment analysis
- [ ] Support for custom entity types
- [ ] Batch processing of multiple documents
- [ ] Word cloud generation
- [ ] Part-of-speech tagging

## 📝 License

This is an educational project for NLP coursework.

## 👨‍💻 Author

Created as a Natural Language Processing subject project.

## 🙏 Acknowledgments

- **spaCy** - For the excellent NER capabilities
- **NLTK** - For WordNet and lexical database
- **Python Community** - For amazing NLP tools

---

**Note**: This application requires an internet connection for the initial download of NLP models, but works offline afterwards.

## 📸 Screenshots

The application features:
- Clean, modern interface with color-coded sections
- Three-tab layout for organized results
- Real-time status updates
- Export functionality for saving results

Enjoy exploring Named Entity Recognition! 🚀
