from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

@app.route("/")
def index():
    with open("articles.json", "r", encoding="utf-8") as f:
        articles = json.load(f)
    return render_template("index.html", articles=articles[:30])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
