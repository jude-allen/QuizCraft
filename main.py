
import random
from datetime import date

from storage import load_decks, load_progress, save_progress, save_deck
from api import fetch_questions
from models import Deck


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self):
        questions = self.deck.questions.copy()
        random.shuffle(questions)
        score = 0

        for q in questions:
            print(f"\n{q.text}")

            if q.choices:
                for i, choice in enumerate(q.choices):
                    print(f"{chr(65 + i)}) {choice}")
                answer = input("Your answer: ").strip().upper()
            else:
                answer = input("Your answer: ").strip()

            if q.check(answer):
                print("Correct! ✓")
                score += 1
            else:
                print(f"Wrong! Correct answer: {q.answer}")

        return {
            "deck": self.deck.name,
            "score": score,
            "total": len(questions),
            "date": str(date.today())
        }


def main():
    name = input("Enter your name: ").strip()
    decks = load_decks()
    progress = load_progress()

    while True:
        print("\n========== QUIZCRAFT ==========")
        print("1. Choose a local deck")
        print("2. Online quiz")
        print("3. View stats")
        print("4. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            for i, deck in enumerate(decks, 1):
                print(f"{i}. {deck.name}")

            try:
                selected = int(input("Choose a deck: "))
                if selected < 1 or selected > len(decks):
                    raise ValueError
            except ValueError:
                print("Invalid deck!")
                continue

            result = QuizSession(decks[selected - 1]).run()

        elif choice == "2":
            try:
                amount = int(input("Number of questions (5-10): "))
                if amount < 5 or amount > 10:
                    raise ValueError
            except ValueError:
                print("Please enter a number between 5 and 10!")
                continue

            difficulty = input(
                "Difficulty (easy/medium/hard, or press Enter for any): "
            ).strip().lower()

            if difficulty not in ["", "easy", "medium", "hard"]:
                print("Invalid difficulty!")
                continue

            questions = fetch_questions(amount, difficulty or None)

            if not questions:
                print("Please use your local decks instead.")
                continue

            online_deck = Deck("Online Quiz", [])
            online_deck.questions = questions
            result = QuizSession(online_deck).run()

            save = input("\nSave these questions as a deck? (y/n): ").strip().lower()

            if save == "y":
                deck_name = input("Enter a deck name: ").strip()

                if deck_name:
                    save_deck(deck_name, questions)
                    decks = load_decks()
                    print(f"'{deck_name}' saved successfully!")
                else:
                    print("Deck name cannot be empty.")

        elif choice == "3":
            print(f"\n========== {name}'S STATS ==========")

            deck_names = [deck.name for deck in decks] + ["Online Quiz"]

            for deck_name in deck_names:
                results = [
                    r for r in progress.get(name, [])
                    if r["deck"] == deck_name
                ]

                if results:
                    best = max(r["score"] for r in results)
                    print(
                        f"{deck_name}: {len(results)} attempts | "
                        f"Best: {best}/{results[0]['total']}"
                    )
                else:
                    print(f"{deck_name}: No attempts yet")

            continue

        elif choice == "4":
            print("Thanks for playing QuizCraft!")
            break

        else:
            print("Invalid option!")
            continue

        print(f"\nScore: {result['score']}/{result['total']}")
        progress.setdefault(name, []).append(result)
        save_progress(progress)


if __name__ == "__main__":
    main()
