# CodeAlpha_FAQChatbot

FAQ chatbot built for the **CodeAlpha AI Internship (Task 2)**. It answers questions about Indian cricket.

## How it works
1. FAQs (questions with alternative phrasings, plus answers) are stored in `faqs.json`.
2. Text is preprocessed with NLTK: lowercase, tokenize, remove stopwords, Porter stemming.
3. Questions are converted to TF-IDF vectors (unigrams and bigrams) with scikit-learn.
4. The user's question is matched to the most similar FAQ using cosine similarity.
5. If the similarity is too low, the bot replies that it could not find an answer.
6. A Flask server and a simple chat page provide the interface.

## Run
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Project files
- `chatbot.py` preprocessing and matching
- `app.py` Flask server
- `templates/index.html` chat UI
- `faqs.json` FAQ data (add your own questions here)

## Screenshot
<img width="1772" height="863" alt="image" src="https://github.com/user-attachments/assets/fddb09a4-8e78-4b83-884d-8f898552123f" />

