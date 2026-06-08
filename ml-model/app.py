from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load Model and Vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Responses for each intent
responses = {
    "greeting": "Hello! How can I help you?",

    "goodbye": "Goodbye! Have a great day.",

    "thanks": "You're welcome! Happy to help.",

    "services": "We provide customer support, order tracking, refunds and order cancellation assistance.",

    "refund": "Please share your order ID.",

    "cancel": "Order can be canceled within 24 hours.",

    "tracking": "Track your order in My Orders section."
}

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json["message"]

    vec = vectorizer.transform([data])

    intent = model.predict(vec)[0]

    response = responses.get(
        intent,
        "Sorry, I could not understand your request."
    )

    return jsonify({
        "intent": intent,
        "response": response
    })

if __name__ == "__main__":
    app.run(port=5000)