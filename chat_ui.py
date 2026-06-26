"""
Simple Tkinter chat UI for the FAQ Chatbot.

Usage:
    python chat_ui.py
"""
import tkinter as tk
from tkinter import scrolledtext
from chatbot import FAQChatbot


class ChatUI:
    def __init__(self, root):
        self.root = root
        self.root.title("FAQ Chatbot")
        self.root.geometry("500x600")
        self.root.configure(bg="#f4f6f8")

        self.bot = FAQChatbot()

        header = tk.Label(
            root, text="💬 FAQ Support Chatbot", font=("Segoe UI", 14, "bold"),
            bg="#2c3e50", fg="white", pady=10
        )
        header.pack(fill="x")

        self.chat_area = scrolledtext.ScrolledText(
            root, wrap="word", state="disabled", font=("Segoe UI", 10),
            bg="white", relief="flat", padx=10, pady=10
        )
        self.chat_area.pack(fill="both", expand=True, padx=10, pady=10)
        self.chat_area.tag_config("user", foreground="#2c3e50", justify="right")
        self.chat_area.tag_config("bot", foreground="#1a7a4c")

        input_frame = tk.Frame(root, bg="#f4f6f8")
        input_frame.pack(fill="x", padx=10, pady=(0, 10))

        self.entry = tk.Entry(input_frame, font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8), ipady=6)
        self.entry.bind("<Return>", lambda event: self.send_message())
        self.entry.focus()

        send_btn = tk.Button(
            input_frame, text="Send", command=self.send_message,
            bg="#2c3e50", fg="white", font=("Segoe UI", 10, "bold"),
            relief="flat", padx=16
        )
        send_btn.pack(side="right")

        self._append_message(
            "Bot", "Hi! I can answer questions about orders, payments, returns, "
            "account help, and more. What would you like to know?"
        )

    def _append_message(self, sender, text):
        self.chat_area.configure(state="normal")
        tag = "user" if sender == "You" else "bot"
        self.chat_area.insert("end", f"{sender}: {text}\n\n", tag)
        self.chat_area.configure(state="disabled")
        self.chat_area.see("end")

    def send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return
        self._append_message("You", user_text)
        self.entry.delete(0, "end")

        answer, matched_pattern, topic_q, score = self.bot.get_response(user_text)
        self._append_message("Bot", answer)


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatUI(root)
    root.mainloop()
