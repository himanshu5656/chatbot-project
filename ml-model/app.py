from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

responses = {
    "greeting": "Hello! How can I help you?",
    "refund": "Please share your order ID.",
    "cancel": "Order can be canceled within 24 hrs.",
    "tracking": "Track your order in My Orders."
}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json["message"]
    vec = vectorizer.transform([data])
    intent = model.predict(vec)[0]

    return jsonify({
        "intent": intent,
        "response": responses[intent]
    })

if __name__ == "__main__":
    app.run(port=5000)