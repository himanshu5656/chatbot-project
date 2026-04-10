# 🤖 Live Customer Support Chatbot

## 📌 Overview

This project is an AI-based customer support chatbot that can understand user queries and respond automatically.

It uses Machine Learning (NLP) to classify user intent and provides relevant responses in real-time.

---

## 🚀 Features

* AI-based intent classification using TF-IDF + Logistic Regression
* Real-time chatbot responses
* Java Spring Boot backend
* Python Flask ML API
* REST API integration (Java ↔ Python)

---

## 🛠️ Tech Stack

* **Backend:** Java (Spring Boot)
* **ML Model:** Python (Scikit-learn, NLP)
* **API:** Flask
* **Testing:** Thunder Client

---

## ⚙️ How to Run

### 1️⃣ Run Python ML API

```bash
cd ml-model
python app.py
```

### 2️⃣ Run Java Backend

```bash
cd chatbot
./mvnw spring-boot:run
```

### 3️⃣ Test API

POST request to:

```
http://localhost:8080/chat
```

Body:

```json
"track my order"
```

---

## 📊 Example Output

```json
{
  "intent": "tracking",
  "response": "Track your order in My Orders."
}
```

---

## 💡 Use Cases

* E-commerce customer support
* Automated help desk
* 24/7 chatbot systems

---

## 👨‍💻 Author

Himanshu Singh
