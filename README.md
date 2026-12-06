# 🛍️ Picksy – Smart E-Commerce FAQ Chatbot

## 1. Introduction

Picksy is a smart e-commerce FAQ chatbot developed using Python and Streamlit.

It helps customers find quick answers to common online shopping questions related to orders, shipping, payments, returns, refunds, products and discounts.

The application provides a simple, interactive and user-friendly interface.

## 2. Objectives

- Provide instant answers to frequently asked questions.
- Improve the online shopping support experience.
- Reduce repetitive customer support queries.
- Provide a simple and attractive chatbot interface.
- Organize FAQ information using JSON.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application framework |
| JSON | FAQ database |
| HTML | UI structure |
| CSS | UI styling |

## 4. Project Features

- Interactive chatbot interface.
- Frequently Asked Questions section.
- Order tracking demo.
- Shipping information.
- Payment assistance.
- Return and refund information.
- Product assistance.
- Discount and coupon information.
- Chat history during the session.
- Responsive dashboard design.

## 5. Project Structure

```text
Picksy/
│
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
└── README.md
```

## 6. Installation

### Step 1: Install Python

Install Python 3.10 or above.

### Step 2: Open the Project

Open the Picksy folder in Visual Studio Code.

### Step 3: Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

Run:

```bash
python -m streamlit run app.py
```

### Step 5: Open in Browser

Visit:

http://localhost:8501

## 7. How It Works

1. The user enters a question in the chatbot.
2. The application receives the question.
3. The chatbot module processes the input.
4. The FAQ database is searched for matching keywords.
5. The most relevant stored answer is returned.
6. If no match is found, a fallback response is displayed.

## 8. Future Enhancements

- AI-powered natural language processing.
- Voice-based chatbot interaction.
- Product recommendation system.
- Real-time order tracking integration.
- Multilingual chatbot support.
- Admin dashboard for managing FAQs.
- Customer feedback and analytics.

## 9. Limitations

- FAQ answers are currently stored in a static JSON file.
- Order tracking is a demonstration feature.
- No real payment gateway is connected.
- The chatbot does not currently use a live AI model.

## 10. Conclusion

Picksy demonstrates how a Python-based chatbot can improve the customer support experience in an e-commerce environment.

It provides a simple platform for answering common shopping questions and can be extended with AI, databases and real-world e-commerce integrations.

---

**Project Name:** Picksy

**Project Type:** E-Commerce FAQ Chatbot

**Framework:** Streamlit

**Language:** Python

**Year:** 2026