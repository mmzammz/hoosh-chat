from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
import requests

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    try:
        translated_input = GoogleTranslator(source='auto', target='en').translate(user_msg)
        response = requests.post("https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1",
                                 headers={"Authorization": "Bearer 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"},
                                 json={"inputs": translated_input})
        response_json = response.json()
        model_output = response_json[0]["generated_text"] if isinstance(response_json, list) else str(response_json)
        translated_output = GoogleTranslator(source='en', target='fa').translate(model_output)
        return jsonify({"response": translated_output})
    except Exception as e:
        return jsonify({"response": f"❌ خطا: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=81)