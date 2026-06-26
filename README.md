# Chatbot for FAQs

An NLP-based chatbot that answers customer-support style questions by matching the user's query against a knowledge base of FAQs using **TF-IDF + cosine similarity** — no external API or paid LLM required.

## 🎯 How it Works

1. Each FAQ topic is stored with **several example phrasings** of the same question (e.g. "Where is my package?", "Track my shipment", "How do I check my delivery status?") plus one answer.
2. All phrasings are preprocessed (lowercased, tokenized, stopwords + filler words removed, lemmatized) and vectorized with **TF-IDF** (unigrams + bigrams).
3. When a user asks something, it's preprocessed the same way and compared against every stored phrasing using **cosine similarity**.
4. The closest matching phrasing tells the bot which FAQ topic to answer from. If nothing is close enough (similarity below a threshold), the bot honestly says it doesn't know instead of guessing.

Storing multiple phrasings per topic (rather than just one canonical question) is what makes the bot robust to how real users actually word things — see the demo transcript below.

## 📂 Project Structure

```
faq-chatbot/
├── chatbot.py              # core NLP logic (preprocessing, TF-IDF, matching) + CLI chat
├── chat_ui.py              # optional simple Tkinter chat window
├── demo.py                 # runs a fixed set of sample queries (no interactive input needed)
├── faqs.json               # knowledge base: 18 topics, ~4-5 phrasings each
├── outputs/
│   └── demo_transcript.txt # saved output of the demo run
└── README.md
```

## 💬 Demo Transcript (excerpt)

```
User: What time are you open?
Bot:  Our support team is available Monday to Saturday, 9 AM to 7 PM...
      (matched phrasing: "What time do you open and close?" | similarity: 0.75)

User: is it safe to use my credit card on your site
Bot:  Yes, all payments are processed through encrypted, PCI-DSS compliant
      payment gateways. We never store your card details on our servers.
      (matched phrasing: "Is it safe to enter my card details?" | similarity: 0.53)

User: Tell me a joke
Bot:  I'm sorry, I don't have an answer for that yet. Could you rephrase,
      or contact our support team directly?
      (no confident match | similarity: 0.00)
```

Full transcript in `outputs/demo_transcript.txt`.

## ▶️ How to Run

```bash
pip install nltk scikit-learn
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"

python chatbot.py       # interactive terminal chat
python demo.py          # non-interactive demo with sample queries
python chat_ui.py       # optional simple GUI chat window (Tkinter)
```

## 🛠️ Tech Stack

- Python 3
- NLTK (tokenization, stopwords, lemmatization)
- scikit-learn (TF-IDF vectorization, cosine similarity)
- Tkinter (optional GUI)

## 💡 Possible Improvements

- Replace TF-IDF with sentence embeddings (e.g. `sentence-transformers`) for true semantic matching, not just lexical overlap
- Add a confidence-based "did you mean...?" suggestion when similarity is borderline
- Log unanswered questions to continuously grow the FAQ knowledge base
- Connect to a live chat widget or messaging platform (WhatsApp/Telegram/web widget)
