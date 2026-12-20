from flask import Flask, jsonify, render_template, request

from chatbot import FAQBot

app = Flask(__name__)
bot = FAQBot()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    message = (request.get_json(silent=True) or {}).get("message", "")
    answer, score = bot.reply(message)
    return jsonify({"answer": answer, "score": round(score, 2)})


if __name__ == "__main__":
    app.run(debug=True)
