# QuizCraft 4.0

QuizCraft is a Python-based quiz application with a terminal interface and a Flask-powered web interface. It supports multiple quiz decks, online questions, saved player progress, and automated testing.

## Features

### Quiz System
- Multiple quiz decks (Python, DBMS, and custom decks)
- Typed and multiple-choice questions
- Randomized questions and answer choices
- Player progress tracking
- Attempts and best-score statistics

### Online Quizzes
- Fetch questions from the Open Trivia Database API
- Difficulty selection (Easy, Medium, Hard)
- Save online questions as local decks
- Offline quiz support
- API timeout and connection error handling

### Web Application
- Flask-powered browser interface
- Browse and select local quiz decks
- Answer questions one at a time
- View scores and incorrect answers
- Track quiz statistics
- Responsive CSS styling

### Automated Testing
- Answer checking tests
- Multiple-choice tests
- Deck loading tests
- API conversion tests using mocked data

## Project Structure

```text
QuizCraft/
│
├── app.py
├── main.py
├── models.py
├── storage.py
├── api.py
├── test_api.py
├── test_quizcraft.py
│
├── decks.json
├── progress.json
├── questions.txt
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── play.html
│   ├── results.html
│   ├── stats.html
│   └── online.html
│
└── static/
    └── style.css
```

## Requirements

- Python 3.x
- Flask
- Requests
- Pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/jude-allen/QuizCraft.git
cd QuizCraft
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

### Terminal Application

```bash
python main.py
```

### Web Application

```bash
flask --app app run
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Running Tests

Run the automated tests:

```bash
python -m pytest -v
```

## Screenshots

Screenshots of the QuizCraft web interface and quiz results can be added here.

## API Used

[Open Trivia Database](https://opentdb.com/)

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JSON
- Requests
- Pytest
- Open Trivia Database API
- Git and GitHub

## Concepts Practised

- Python OOP
- Classes and objects
- JSON file handling
- API integration
- Exception handling
- HTML entity decoding
- Flask routes and sessions
- HTML templates using Jinja
- HTTP GET and POST requests
- Automated testing with Pytest
- Mocking API responses

## Author

**Jude Allen**

GitHub: [jude-allen](https://github.com/jude-allen)
