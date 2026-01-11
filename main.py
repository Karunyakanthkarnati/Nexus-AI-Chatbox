from google import genai
from flask import Flask, request, jsonify , render_template

client = genai.Client(api_key="AIzaSyBsSRZFvAAvHF830z1wsxya5GVryPPYwY8")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
   prompt = request.json["message"]
   response =  client.models.generate_content(
       model="gemini-2.5-flash",
       contents=prompt,
   )
   return jsonify({"response": response.text})
app.run(port="8000")
