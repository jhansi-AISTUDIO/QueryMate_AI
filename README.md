# 🤖 QueryMate AI – FAQ Chatbot

## 📌 Project Overview

QueryMate AI is an intelligent FAQ chatbot developed using Python and Streamlit. It helps users get answers to frequently asked questions through a simple, interactive, and user-friendly web interface.

The chatbot processes user questions, searches for relevant answers from an FAQ dataset, and displays suitable responses. It is designed to make information retrieval easier and faster.

## ✨ Features

- Interactive chatbot interface.
- FAQ-based question answering.
- User-friendly Streamlit dashboard.
- Text preprocessing for better question handling.
- Chat history storage using SQLite.
- User feedback collection.
- Analytics dashboard for chatbot activity.

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Scikit-learn

## 📂 Project Structure

```text
QueryMate_AI/
│
├── app.py
├── chatbot.py
├── database.py
├── preprocessing.py
├── analytics.py
├── faq_data.csv
├── querymate.db
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jhansi-AISTUDIO/QueryMate_AI.git
```

### 2. Open the project folder

```bash
cd QueryMate_AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. The user enters a question in the chatbot.
2. The question is processed using text preprocessing.
3. The chatbot compares the question with the available FAQ data.
4. A suitable answer is displayed to the user.
5. Chat history and feedback are stored in the SQLite database.

## 🎯 Project Objective

The main objective of QueryMate AI is to build an interactive FAQ chatbot that provides quick answers, simplifies information retrieval, and demonstrates the practical use of Python and AI-related technologies.

## 🎓 Internship

**CodeAlpha AI Internship – Task 2**

## 👩‍💻 Author

Jhansi

GitHub: https://github.com/jhansi-AISTUDIO
