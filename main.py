
import random


def load_questions(path):
    questions = []
    with open(path, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if "|" not in line:
                print(f"Warning: Skipping invalid line: {line}")
                continue

            q, a = (part.strip() for part in line.split("|", 1))
            if q and a:
                questions.append({"question": q, "answer": a})

    return questions


def ask_question(q):
    print(f"\n{q['question']}")
    answer = input("Your answer: ").strip().lower()

    if answer == q["answer"].strip().lower():
        print("Correct! ✓")
        return True

    print(f"Wrong! Correct answer: {q['answer']}")
    return False


def start_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No questions available!")
        return

    random.shuffle(questions)

    try:
        total = int(input(f"\nHow many questions? (1-{len(questions)}): "))
        if not 1 <= total <= len(questions):
            print("Invalid question count!")
            return
    except ValueError:
        print("Enter a valid number!")
        return

    wrong = []
    score = 0

    for q in questions[:total]:
        if ask_question(q):
            score += 1
        else:
            wrong.append(q)

    print("\n========== RESULTS ==========")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {score / total * 100:.2f}%")

    if wrong:
        print("\n========== WRONG ANSWERS ==========")
        for q in wrong:
            print(f"Question: {q['question']}")
            print(f"Correct Answer: {q['answer']}")
    else:
        print("\nPerfect score! All answers are correct!")


def main():
    while True:
        start_quiz()
        choice = input("\nPlay again? (y/n): ").strip().lower()

        if choice != "y":
            print("Thanks for playing QuizCraft!")
            break


if __name__ == "__main__":
    main()
