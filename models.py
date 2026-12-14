
class Question:
    def __init__(self, data):
        self.text = data["text"]
        self.answer = data["answer"]
        self.choices = data.get("choices", [])

    def check(self, answer):
        if self.choices:
            answer = answer.strip().upper()

            if answer and answer in "ABCD"[:len(self.choices)]:
                answer = self.choices[ord(answer) - ord("A")]

        return answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [Question(q) for q in questions]
