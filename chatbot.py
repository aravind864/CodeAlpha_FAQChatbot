"""
Chatbot for FAQs
-----------------
A simple NLP-based chatbot that answers user questions by matching them
against a knowledge base of FAQs using TF-IDF + cosine similarity.

Each FAQ topic is represented by several example phrasings ("patterns")
of the same question, which makes matching far more robust to how a real
user might actually word their question.

Pipeline:
  1. Load FAQ topics (each with multiple phrasing patterns + one answer)
     from faqs.json
  2. Preprocess text (lowercase, tokenize, remove stopwords/filler words,
     lemmatize)
  3. Vectorize every pattern (across all topics) with TF-IDF
  4. For a new user query: preprocess -> vectorize -> compute cosine
     similarity against every pattern -> the pattern with the highest
     similarity tells us which FAQ topic to answer from (or we admit we
     don't know, if the best similarity is too low)

Usage:
    python chatbot.py            # interactive chat in the terminal
    python demo.py               # run a fixed set of sample queries
"""

import json
import os
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FAQ_PATH = os.path.join(os.path.dirname(__file__), "faqs.json")
SIMILARITY_THRESHOLD = 0.20  # below this, the bot admits it doesn't know

lemmatizer = WordNetLemmatizer()

# Standard English stopwords, plus a curated list of generic filler verbs
# that carry little topic signal but otherwise dominate short questions
# (e.g. "get", "want", "need") - removing them noticeably improves matching.
EXTRA_FILLER_WORDS = {
    "get", "want", "need", "make", "please", "tell", "know", "go",
    "would", "could", "like", "ill", "im", "ive", "thing", "right",
}
STOPWORDS = set(stopwords.words("english")) | EXTRA_FILLER_WORDS


def preprocess(text: str) -> str:
    """Lowercase, tokenize, remove punctuation/stopwords, lemmatize."""
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [t for t in tokens if t not in string.punctuation]
    tokens = [t for t in tokens if t.isalpha()]
    tokens = [t for t in tokens if t not in STOPWORDS]
    tokens = [lemmatizer.lemmatize(t) for t in tokens]
    return " ".join(tokens)


class FAQChatbot:
    def __init__(self, faq_path=FAQ_PATH):
        with open(faq_path, "r", encoding="utf-8") as f:
            self.topics = json.load(f)

        # Flatten: every pattern becomes one row, tagged with its topic index
        self.pattern_texts = []
        self.pattern_topic_idx = []
        for topic_idx, topic in enumerate(self.topics):
            for pattern in topic["patterns"]:
                self.pattern_texts.append(pattern)
                self.pattern_topic_idx.append(topic_idx)

        self.processed_patterns = [preprocess(p) for p in self.pattern_texts]

        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        self.pattern_vectors = self.vectorizer.fit_transform(self.processed_patterns)

    def get_response(self, user_query: str):
        """Returns (answer, matched_pattern, topic_question, similarity_score)."""
        processed_query = preprocess(user_query)
        query_vector = self.vectorizer.transform([processed_query])

        similarities = cosine_similarity(query_vector, self.pattern_vectors)[0]
        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < SIMILARITY_THRESHOLD:
            return (
                "I'm sorry, I don't have an answer for that yet. "
                "Could you rephrase, or contact our support team directly?",
                None,
                None,
                best_score,
            )

        topic_idx = self.pattern_topic_idx[best_idx]
        topic = self.topics[topic_idx]
        matched_pattern = self.pattern_texts[best_idx]
        return topic["answer"], matched_pattern, topic["patterns"][0], best_score


def main():
    print("=" * 60)
    print(" FAQ Chatbot (type 'quit' or 'exit' to stop)")
    print("=" * 60)

    bot = FAQChatbot()
    print(f"Loaded {len(bot.topics)} FAQ topics ({len(bot.pattern_texts)} phrasings). Ask me anything!\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit", "bye"}:
            print("Bot: Goodbye! Have a great day.")
            break

        answer, matched_pattern, topic_q, score = bot.get_response(user_input)
        if matched_pattern:
            print(f"Bot: {answer}")
            print(f"     (matched: \"{matched_pattern}\" | similarity: {score:.2f})\n")
        else:
            print(f"Bot: {answer}\n")


if __name__ == "__main__":
    main()
