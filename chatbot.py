import json
import re

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("stopwords", quiet=True)

KEEP = {"who", "when", "where", "how", "which", "what", "most", "first"}
QUESTION_WORDS = {"who", "when", "where", "how", "which", "what"}
STOP = set(stopwords.words("english")) - KEEP
STEM = PorterStemmer()
THRESHOLD = 0.3
LIVE_WORDS = {"current", "currently", "latest", "now", "today", "present", "recent", "newest"}

GREETINGS = {"hi", "hello", "hey", "hii", "namaste", "good morning", "good evening"}
LIVE_REPLY = "I only know historical cricket facts, so I cannot answer about current or latest events. Please check the BCCI website or ESPNcricinfo for live updates."
FALLBACK = "Sorry, I could not find an answer to that. Try asking about Indian cricket records, World Cups, the IPL, stadiums or famous players."


def preprocess(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(STEM.stem(t) for t in tokens if t not in STOP)


class FAQBot:
    def __init__(self, path="faqs.json"):
        with open(path, encoding="utf-8") as f:
            faqs = json.load(f)
        self.answers = []
        self.questions = []
        for item in faqs:
            for q in item["q"]:
                self.questions.append(q)
                self.answers.append(item["a"])
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        processed = [preprocess(q) for q in self.questions]
        self.matrix = self.vectorizer.fit_transform(processed)
        self.content = [set(p.split()) - QUESTION_WORDS for p in processed]

    def reply(self, message):
        message = message.strip()
        if not message:
            return "Please type a question.", 0.0
        if message.lower().strip("!. ") in GREETINGS:
            return "Hello! Ask me anything about Indian cricket.", 1.0
        if LIVE_WORDS & set(re.findall(r"[a-z]+", message.lower())):
            return LIVE_REPLY, 0.0
        cleaned = preprocess(message)
        vec = self.vectorizer.transform([cleaned])
        scores = cosine_similarity(vec, self.matrix)[0]
        best = int(scores.argmax())
        shared = set(cleaned.split()) & self.content[best]
        if scores[best] < THRESHOLD or not shared:
            return FALLBACK, float(scores[best])
        return self.answers[best], float(scores[best])
