
import sqlite3
import pandas as pd

DATABASE_NAME = "querymate.db"


# CREATE DATABASE AND TABLES
def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            category TEXT,
            confidence REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            feedback TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# SAVE CHAT
def save_chat(question, answer, category, confidence):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chat_history
        (question, answer, category, confidence)
        VALUES (?, ?, ?, ?)
    """, (question, answer, category, confidence))

    conn.commit()
    conn.close()


# SAVE USER FEEDBACK
def save_feedback(question, feedback):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO feedback (question, feedback)
        VALUES (?, ?)
    """, (question, feedback))

    conn.commit()
    conn.close()


# GET CHAT HISTORY
def get_chat_history():

    conn = sqlite3.connect(DATABASE_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM chat_history ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


# GET FEEDBACK
def get_feedback():

    conn = sqlite3.connect(DATABASE_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM feedback ORDER BY id DESC",
        conn
    )

    conn.close()

    return df
