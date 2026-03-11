# 🐕 MINUS — OSINT Text Analyzer

MINUS is a simple OSINT-style text analysis tool for `.txt` files.

## Features
- Word frequency analysis
- Lemmatization (spaCy)
- TF-IDF keyword extraction
- N-gram detection
- Word cloud visualization
- CSV and JSON export

## Installation
# Run these commands in your terminal
pip install -r requirements.txt
python -m spacy download fr_core_news_md

## Usage
python minus_osint_analyzer.py
Then enter the folder containing your `.txt` files (for example `corpus/`).

## Output
- `frequences_minus.csv` — word frequencies
- `analyse_minus.json` — complete report
- Graphs and wordclouds in Python windows

## License
MIT License
