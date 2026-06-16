# memory_patterns.py
"""
Pattern di memoria per agent. Implementazioni pure Python, zero framework.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

# ── Pattern 1: Buffer Memory (semplice, non scala) ─────────────

class BufferMemory:
    """Tiene TUTTI i messaggi. Problema: supera il token limit."""

    def __init__(self):
        self.messages = []

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})

    def get_messages(self):
        return self.messages.copy()

# ── Pattern 2: Window Memory (ultimi N messaggi) ───────────────

class WindowMemory:
    """Tiene solo gli ultimi N scambi. Perde contesto vecchio."""

    def __init__(self, window_size=10):
        self.messages = []
        self.window_size = window_size

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})
        # Tieni solo gli ultimi N messaggi
        if len(self.messages) > self.window_size * 2:
            self.messages = self.messages[-self.window_size * 2:]

    def get_messages(self):
        return self.messages.copy()

# ── Pattern 3: Summary Memory (riassume il vecchio) ────────────

class SummaryMemory:
    """Quando i messaggi superano il limite, riassume quelli vecchi.
    Buon compromesso tra contesto e token usage."""

    def __init__(self, max_messages=20):
        self.messages = []
        self.summary = ""
        self.max_messages = max_messages

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})

        if len(self.messages) > self.max_messages:
            self._summarize()

    def _summarize(self):
        """Riassume i messaggi vecchi usando l'LLM."""
        old_messages = self.messages[:len(self.messages) // 2]
        old_text = "\n".join(f"{m['role']}: {m['content']}" for m in old_messages)

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Riassumi questa conversazione in modo conciso, preservando i fatti chiave."
                },
                {"role": "user", "content": old_text}
            ],
            max_tokens=300
        )

        self.summary = response.choices[0].message.content
        self.messages = self.messages[len(self.messages) // 2:]

    def get_messages(self):
        msgs = []
        if self.summary:
            msgs.append({
                "role": "system",
                "content": f"Riassunto conversazione precedente: {self.summary}"
            })
        msgs.extend(self.messages)
        return msgs

# ── Pattern 4: Persistent Memory (sopravvive al restart) ───────

class PersistentMemory:
    """Memoria che persiste su file. L'agent ricorda tra sessioni."""

    def __init__(self, filepath="memory.json"):
        self.filepath = filepath
        self.messages = self._load()

    def _load(self):
        try:
            with open(self.filepath) as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def _save(self):
        with open(self.filepath, "w") as f:
            json.dump(self.messages, f, indent=2, ensure_ascii=False)

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})
        self._save()

    def get_messages(self, last_n=None):
        if last_n:
            return self.messages[-last_n:]
        return self.messages.copy()

    def clear(self):
        self.messages = []
        self._save()

# ── Demo: agent con memoria ────────────────────────────────────

def chat_with_memory():
    memory = SummaryMemory(max_messages=20)
    system_msg = {"role": "system", "content": "Sei un assistente con memoria. Ricorda le info della conversazione."}

    print("Chat con memoria (scrivi 'quit' per uscire)")
    while True:
        user_input = input("\nTu: ")
        if user_input.lower() == "quit":
            break

        memory.add("user", user_input)

        messages = [system_msg] + memory.get_messages()
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        reply = response.choices[0].message.content
        memory.add("assistant", reply)
        print(f"Agent: {reply}")

if __name__ == "__main__":
    chat_with_memory()
