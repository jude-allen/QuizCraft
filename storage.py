
import json
import os

from models import Deck


def load_decks(path="decks.json"):
    with open(path, "r") as file:
        data = json.load(file)

    return [Deck(name, questions) for name, questions in data.items()]


def load_progress(path="progress.json"):
    if not os.path.exists(path):
        with open(path, "w") as file:
            json.dump({}, file)

    with open(path, "r") as file:
        return json.load(file)


def save_progress(progress, path="progress.json"):
    with open(path, "w") as file:
        json.dump(progress, file, indent=4)


def save_deck(name, questions, path="decks.json"):
    with open(path, "r") as file:
        decks = json.load(file)

    decks[name] = [
        {
            "text": q.text,
            "answer": q.answer,
            "choices": q.choices
        }
        for q in questions
    ]

    with open(path, "w") as file:
        json.dump(decks, file, indent=4)
