
import json
import api
from models import Question
from storage import load_decks


def test_answer_checking():
    q = Question({"text": "Language?", "answer": "Python"})
    assert q.check("  pYtHoN  ") is True


def test_multiple_choice():
    q = Question({
        "text": "Capital of France?",
        "answer": "Paris",
        "choices": ["Paris", "London", "Rome", "Berlin"]
    })
    assert q.check("A") is True


def test_load_deck(tmp_path):
    data = {
        "Python": [
            {"text": "2 + 2?", "answer": "4"}
        ]
    }

    file = tmp_path / "decks.json"
    file.write_text(json.dumps(data))

    decks = load_decks(file)

    assert decks[0].name == "Python"
    assert decks[0].questions[0].answer == "4"


def test_api_conversion(monkeypatch):
    sample = {
        "response_code": 0,
        "results": [{
            "question": "What is 2 + 2?",
            "correct_answer": "4",
            "incorrect_answers": ["1", "2", "3"]
        }]
    }

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return sample

    monkeypatch.setattr(
        api.requests,
        "get",
        lambda *args, **kwargs: FakeResponse()
    )

    questions = api.fetch_questions(1)

    assert len(questions) == 1
    assert questions[0].text == "What is 2 + 2?"
    assert questions[0].answer == "4"
    assert len(questions[0].choices) == 4
