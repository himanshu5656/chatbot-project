# Nexora AI – Customer Support Reimagined

## Overview

Nexora AI is an AI-powered customer support chatbot developed using Java Spring Boot, Python Flask, and Machine Learning.

The chatbot can understand user queries, classify user intent using Natural Language Processing (NLP), and provide automated responses in real time.

The project demonstrates the integration of a Machine Learning model with a web application using REST APIs.

---

## Features

* AI-powered intent classification
* Real-time chatbot responses
* Modern Galaxy-themed UI
* Typing indicator for better user experience
* Order tracking assistance
* Refund support
* Order cancellation support
* Customer service information
* Java Spring Boot and Python Flask integration
* REST API communication

---

## Tech Stack

### Backend

* Java
* Spring Boot

### Machine Learning

* Python
* Scikit-learn
* TF-IDF Vectorization
* Logistic Regression

### Frontend

* HTML
* CSS
* JavaScript

### API

* Flask REST API

---

## Supported Intents

| User Query     | Intent            |
| -------------- | ----------------- |
| hello          | Greeting          |
| bye            | Goodbye           |
| thank you      | Thanks            |
| track my order | Order Tracking    |
| refund status  | Refund            |
| cancel order   | Cancellation      |
| services       | Customer Services |

---

## Project Architecture

User → Frontend (HTML/CSS/JS)

↓

Spring Boot Backend

↓

Flask REST API

↓

Machine Learning Model

↓

Intent Prediction

↓

Response Returned to User

---

## How to Run

### Step 1: Run the ML Service

```bash
cd ml-model
python app.py
```

The Flask API will start on:

```text
http://127.0.0.1:5000
```

### Step 2: Run Spring Boot Application

```bash
cd chatbot
./mvnw spring-boot:run
```

The application will start on:

```text
http://localhost:8080
```

### Step 3: Open the Chatbot

Open your browser and visit:

```text
http://localhost:8080/index.html
```

---

## Sample Conversation

User:
hello

Bot:
Hello! How can I help you?

User:
what services do you provide

Bot:
We provide customer support, order tracking, refunds and order cancellation assistance.

User:
track my order

Bot:
Track your order in My Orders section.

User:
thank you

Bot:
You're welcome! Happy to help.

---

## Learning Outcomes

Through this project I learned:

* Machine Learning model training
* NLP-based intent classification
* REST API development
* Spring Boot backend development
* Flask API integration
* Frontend UI design
* End-to-end AI application development

---

## Future Improvements

* Database integration
* User authentication
* Chat history storage
* OpenAI/Gemini API integration
* Voice-based interaction
* Deployment on cloud platforms

---

## Author

Himanshu Singh

B.Tech CSE Student

Passionate about Java Development, Machine Learning, and AI Applications.
