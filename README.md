# QuizCraft 3.0

A Python-based terminal quiz application featuring multiple quiz decks, saved player progress, and online questions from the Open Trivia Database API.

## Features
- Multiple quiz decks (Python, DBMS, and custom decks)
- Typed and multiple-choice questions
- Randomized questions and answer choices
- Player-specific progress tracking
- Attempts and best-score statistics
- Online quizzes using the Open Trivia Database API
- Difficulty selection (Easy, Medium, Hard)
- Save online questions as local decks
- Offline quiz support
- API timeout and connection error handling

## Project Structure
- `main.py` - Main menu and quiz session
- `models.py` - Question and Deck classes
- `storage.py` - JSON file handling
- `api.py` - Online API integration
- `decks.json` - Quiz questions
- `progress.json` - Saved player results

## Requirements
- Python 3.x
- requests

## Installation

Install the required package:

```bash
python -m pip install requests
```

## How to Run

Run the application:

```bash
python main.py
```

## API Used
[Open Trivia Database](https://opentdb.com/)

## Concepts Practised
- Python OOP
- Classes and objects
- JSON file handling
- API integration using requests
- Working with nested JSON data
- Exception handling
- HTML entity decoding
- Lists and dictionaries
- Modules and imports

## Author
Jude Allen