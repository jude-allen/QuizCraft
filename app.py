
from flask import Flask, render_template, request, redirect, url_for, session
from storage import load_decks, load_progress, save_progress
from api import fetch_questions
from models import Question
from datetime import date
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "quizcraft-local-key")


@app.route("/")
def home():
    return render_template("index.html", decks=load_decks())


@app.route("/online", methods=["GET", "POST"])
def online():
    if request.method == "POST":
        try:
            amount = int(request.form["amount"])
            if not 5 <= amount <= 10:
                raise ValueError
        except ValueError:
            return render_template("online.html", error="Choose between 5 and 10 questions.")

        difficulty = request.form["difficulty"]
        questions = fetch_questions(amount, difficulty or None)

        if not questions:
            return render_template(
                "online.html",
                error="Unable to fetch questions. Please try again."
            )

        session["deck"] = "Online Quiz"
        session["questions"] = [
            {"text": q.text, "answer": q.answer, "choices": q.choices}
            for q in questions
        ]
        session["current"] = 0
        session["score"] = 0
        session["mistakes"] = []
        session["player"] = "Player"

        return redirect(url_for("play", deck_name="Online Quiz"))

    return render_template("online.html")


@app.route("/play/<deck_name>", methods=["GET", "POST"])
def play(deck_name):
    if session.get("deck") != deck_name or "questions" not in session:
        decks = {deck.name: deck for deck in load_decks()}

        if deck_name not in decks:
            return redirect(url_for("home"))

        session["deck"] = deck_name
        session["questions"] = [
            {"text": q.text, "answer": q.answer, "choices": q.choices}
            for q in decks[deck_name].questions
        ]
        session["current"] = 0
        session["score"] = 0
        session["mistakes"] = []
        session["player"] = "Player"

    questions = session["questions"]
    current = session["current"]

    if current >= len(questions):
        return redirect(url_for("results"))

    question = Question(questions[current])

    if request.method == "POST":
        submitted_index = request.form.get("question_index", type=int)

        if submitted_index != current:
            return redirect(url_for("play", deck_name=deck_name))

        answer = request.form.get("answer", "")

        if question.check(answer):
            session["score"] += 1
        else:
            session["mistakes"].append({
                "question": question.text,
                "answer": question.answer
            })

        session["current"] += 1
        return redirect(url_for("play", deck_name=deck_name))

    return render_template(
        "play.html",
        question=questions[current],
        current=current + 1,
        question_index=current,
        total=len(questions)
    )


@app.route("/results")
def results():
    if "questions" not in session:
        return redirect(url_for("home"))

    if session["current"] < len(session["questions"]):
        return redirect(url_for(
            "play", deck_name=session["deck"]
        ))

    result = {
        "deck": session["deck"],
        "score": session["score"],
        "total": len(session["questions"]),
        "date": str(date.today())
    }

    mistakes = session["mistakes"]

    progress = load_progress()
    progress.setdefault(session["player"], []).append(result)
    save_progress(progress)

    for key in ["questions", "current", "score", "mistakes", "deck"]:
        session.pop(key, None)

    return render_template(
        "results.html",
        result=result,
        mistakes=mistakes
    )


@app.route("/stats")
def stats():
    return render_template("stats.html", progress=load_progress())


if __name__ == "__main__":
    app.run(debug=True)
