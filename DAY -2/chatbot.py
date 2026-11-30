import json
from pathlib import Path


class BaseBot:
    def __init__(self, name: str) -> None:
        self.name = name

    def __str__(self) -> str:
        return f"Bot({self.name})"


class ChatBot(BaseBot):
    def __init__(self, name: str, history_file: str = "chat_history.json") -> None:
        super().__init__(name)
        self.history_file = Path(history_file)
        self.messages: list[dict[str, str]] = self.load_history()

    def add_message(self, role: str, content: str) -> None:
        if not role or not content:
            raise ValueError("Role and content cannot be empty.")
        self.messages.append({"role": role, "content": content})

    def get_reply(self, user_message: str) -> str:
        self.add_message("user", user_message)
        lowered = user_message.lower()
        responses: dict[str, str] = {
            "hello": f"Hello! I am {self.name}. How can I help you today?",
            "help": "Ask me about Python, files, or JSON.",
            "bye": "Goodbye! Have a great day.",
        }
        try:
            reply = responses[lowered]
        except KeyError:
            reply = f"[{self.name}] Echo: {user_message}"
        self.add_message("assistant", reply)
        return reply

    def save_history(self) -> None:
        try:
            with open(self.history_file, "w", encoding="utf-8") as file:
                json.dump(self.messages, file, indent=2)
        finally:
            pass

    def load_history(self) -> list[dict[str, str]]:
        try:
            with open(self.history_file, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except FileNotFoundError:
            return []