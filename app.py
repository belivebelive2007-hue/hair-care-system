import os, requests
from html import escape
from flask import Flask, request, send_file

app = Flask(__name__)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
RULES = ("You are a hair care advisor. Answer briefly in simple English without markdown. "
         "If the question is not about hair or scalp, reply: I only answer hair care questions. "
         "For sores or sudden hair loss, advise seeing a doctor.")
@app.route("/")
def home():
    return send_file("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    body = {"systemInstruction": {"parts": [{"text": RULES}]},
            "contents": [{"parts": [{"text": request.form["question"]}]}]}
    try:
        r = requests.post(URL, json=body, timeout=120,
                          headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        print(r.status_code, r.text)
        r.raise_for_status()
        answer = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        print(e)
        answer = "An error occured. Check the terminal."
    return f'<meta charset="utf-8"><h1>Answer</h1><p style="white-space:pre-wrap">{escape(answer)}</p><a href="/">Ask again</a>'

if __name__ == "__main__":
    app.run(debug=True)