import os, requests
from html import escape
from flask import Flask, request, send_file

app = Flask(__name__)
BASE = "https://generativelanguage.googleapis.com/v1beta/models/"
MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.5-flash-lite"]
RULES = ("You are a hair care advisor. Answer briefly in simple English without markdown. "
         "If the question is not about hair or scalp, reply: I only answer hair care questions. "
         "For sores or sudden hair loss, advise seeing a doctor.")
CSS = '<meta charset="utf-8"><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/static/style.css">'

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    body = {"systemInstruction": {"parts": [{"text": RULES}]},
            "contents": [{"parts": [{"text": request.form["question"]}]}]}
    answer = "The AI is busy. Please try again in a minute."
    for model in MODELS:
        try:
            r = requests.post(BASE + model + ":generateContent", json=body, timeout=40,
                              headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            r.raise_for_status()
            answer = r.json()["candidates"][0]["content"]["parts"][0]["text"]
            break
        except Exception as e:
            print(model, e)
    return f'{CSS}<h1>Answer</h1><p style="white-space:pre-wrap">{escape(answer)}</p><a href="/">Ask again</a>'

if __name__ == "__main__":
    app.run()
