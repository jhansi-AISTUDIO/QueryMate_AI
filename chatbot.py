
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocessing import clean_text


class FAQChatbot:

    def __init__(self, csv_file="faq_data.csv"):

        # Load FAQ dataset
        self.data = pd.read_csv(csv_file)

        self.questions = self.data["question"].fillna("").tolist()

        self.answers = self.data["answer"].fillna("").tolist()

        self.categories = self.data["category"].fillna("General").tolist()

        # Clean FAQ questions
        self.cleaned_questions = [
            clean_text(question)
            for question in self.questions
        ]

        # Convert text into numerical vectors
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.question_vectors = self.vectorizer.fit_transform(
            self.cleaned_questions
        )

    def get_response(self, user_question):

        # Clean user input
        cleaned_input = clean_text(user_question)

        if not cleaned_input:
            return {
                "answer": "Please enter a valid question.",
                "confidence": 0,
                "category": "General",
                "matched_question": ""
            }

        # Convert user question into vector
        user_vector = self.vectorizer.transform(
            [cleaned_input]
        )

        # Calculate similarity
        similarities = cosine_similarity(
            user_vector,
            self.question_vectors
        ).flatten()

        # Find best matching question
        best_index = similarities.argmax()

        score = float(similarities[best_index])

        # Minimum matching threshold
        if score < 0.12:

            return {
                "answer": (
                    "Sorry! I couldn't find a suitable answer. "
                    "Please ask me about Artificial Intelligence, "
                    "Machine Learning or NLP."
                ),
                "confidence": round(score * 100, 2),
                "category": "Unanswered",
                "matched_question": ""
            }

        # Return best matching answer
        return {
            "answer": self.answers[best_index],
            "confidence": round(score * 100, 2),
            "category": self.categories[best_index],
            "matched_question": self.questions[best_index]
        }
