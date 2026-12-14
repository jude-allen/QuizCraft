
from api import fetch_questions

questions = fetch_questions(5, "easy")

for q in questions:
    print(f"\n{q.text}")
    for i, choice in enumerate(q.choices):
        print(f"{chr(65 + i)}) {choice}")
