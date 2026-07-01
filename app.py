from flask import Flask, render_template, request, session, redirect, url_for
from game import EmotionGame, get_random_emotion

app = Flask(__name__)
app.secret_key = "dev-secret-key"


@app.route("/")
def index():
    emotion = get_random_emotion()
    session["emotion"] = emotion
    session["attempts_left"] = 5
    session.pop("result", None)
    return redirect(url_for("guess"))


@app.route("/guess", methods=["GET", "POST"])
def guess():
    if request.method == "POST":
        user_guess = request.form["guess"]
        emotion = session.get("emotion")
        if emotion is None:
            return redirect(url_for("index"))

        game = EmotionGame(emotion)
        game.attempts_left = session.get("attempts_left", 5)

        correct = game.check_guess(user_guess)
        session["attempts_left"] = game.attempts_left

        if correct:
            session["result"] = "You Win!"
        elif game.is_over():
            session["result"] = "You Lose!"

        return redirect(url_for("guess"))

    emotion = session.get("emotion")
    if emotion is None:
        return redirect(url_for("index"))

    result = session.get("result")
    if result:
        return render_template(
            "result.html",
            result=result,
            emotion=emotion["emotion"]
        )

    game = EmotionGame(emotion)
    game.attempts_left = session.get("attempts_left", 5)

    return render_template(
        "game.html",
        hints=game.get_hints(),
        attempts=game.attempts_left
    )


if __name__ == "__main__":
    app.run(debug=True)