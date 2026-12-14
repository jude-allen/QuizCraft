
import random
from datetime import date

from storage import load_decks, load_progress, save_progress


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
        print("1. Choose a deck")
        print("2. View stats")
        print("3. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            for i, deck in enumerate(decks, 1):
                print(f"{i}. {deck.name}")

            try:
                selected = int(input("Choose a deck: "))
                deck = decks[selected - 1]
                if selected < 1 or selected > len(decks):
                    raise IndexError
            except (ValueError, IndexError):
                print("Invalid deck!")
                continue

            result = QuizSession(deck).run()

            print(f"\nScore: {result['score']}/{result['total']}")

            progress.setdefault(name, []).append(result)
            save_progress(progress)

        elif choice == "2":
            print(f"\n========== {name}'S STATS ==========")

            for deck in decks:
                results = [
                    r for r in progress.get(name, [])
                    if r["deck"] == deck.name
                ]

                if results:
                    best = max(r["score"] for r in results)
                    print(f"{deck.name}: {len(results)} attempts | Best: {best}/{results[0]['total']}")
                else:
                    print(f"{deck.name}: No attempts yet")

        elif choice == "3":
            print("Thanks for playing QuizCraft!")
            break

        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()
