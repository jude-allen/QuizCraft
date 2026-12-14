
import requests
import random
import html

from models import Question


def fetch_questions(amount, difficulty=None):
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            "https://opentdb.com/api.php",
            params=params,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        if data.get("response_code") != 0:
            print("No questions available for these settings!")
            return []

        questions = []

        for item in data["results"]:
            text = html.unescape(item["question"])
            answer = html.unescape(item["correct_answer"])
            choices = [
                html.unescape(choice)
                for choice in item["incorrect_answers"]
            ]

            choices.append(answer)
            random.shuffle(choices)

            questions.append(Question({
                "text": text,
                "answer": answer,
                "choices": choices
            }))

        return questions

    except requests.RequestException:
        print("Unable to connect to the API. Check your internet connection!")
        return []
