

import os
from dotenv import load_dotenv
from google import genai
from flask import Flask, request, jsonify, render_template

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    prompt = request.json["message"]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return jsonify({"response": response.text})

if __name__ == "__main__":
    app.run(port=8000, debug=True)
