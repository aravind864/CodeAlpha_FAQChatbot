"""
Non-interactive demo for the FAQ chatbot — runs a fixed set of sample
queries (including paraphrased/misspelled ones) and prints/saves the bot's
responses. Useful for testing and for generating a demo transcript.
"""
import os
from chatbot import FAQChatbot

OUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

SAMPLE_QUERIES = [
    "What time are you open?",
    "I forgot my password, how do I get a new one?",
    "Where is my package?",
    "Can I get my money back if I don't like the product?",
    "What cards can I pay with?",
    "Tell me a joke",  # should trigger fallback
    "is cash on delivery available",
    "how to make an account",
    "my product arrived broken what now",
    "do you ship outside the country",
    "what's your refund process",
    "is it safe to use my credit card on your site",
    "I want to register a new account",
]

if __name__ == "__main__":
    bot = FAQChatbot()
    lines = []
    for q in SAMPLE_QUERIES:
        answer, matched_pattern, topic_q, score = bot.get_response(q)
        lines.append(f"User: {q}")
        if matched_pattern:
            lines.append(f"Bot:  {answer}")
            lines.append(f"      (matched phrasing: \"{matched_pattern}\" | similarity: {score:.2f})")
        else:
            lines.append(f"Bot:  {answer}")
            lines.append(f"      (no confident match | similarity: {score:.2f})")
        lines.append("")

    transcript = "\n".join(lines)
    print(transcript)

    with open(os.path.join(OUT_DIR, "demo_transcript.txt"), "w") as f:
        f.write(transcript)
    print(f"\nSaved transcript to {os.path.join(OUT_DIR, 'demo_transcript.txt')}")
