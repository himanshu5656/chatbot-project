import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

data = {
    "text": [

        # Greeting
        "hello", "hi", "hey", "good morning",
        "good evening", "how are you",

        # Goodbye
        "bye", "goodbye", "see you",
        "take care", "see you later",

        # Thanks
        "thank you", "thanks",
        "thankyou", "thanks a lot",

        # Tracking
        "track my order",
        "where is my order",
        "order status",
        "track order",

        # Refund
        "refund status",
        "refund my money",
        "when will i get refund",

        # Cancel
        "cancel order",
        "cancel my order",
        "i want to cancel order",

        # Services
        "what services do you provide",
        "services",
        "customer support",
        "what can you do"
    ],

    "intent": [

        "greeting","greeting","greeting",
        "greeting","greeting","greeting",

        "goodbye","goodbye","goodbye",
        "goodbye","goodbye",

        "thanks","thanks",
        "thanks","thanks",

        "tracking","tracking",
        "tracking","tracking",

        "refund","refund","refund",

        "cancel","cancel","cancel",

        "services","services",
        "services","services"
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])

model = LogisticRegression(max_iter=1000)
model.fit(X, df["intent"])

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained successfully!")