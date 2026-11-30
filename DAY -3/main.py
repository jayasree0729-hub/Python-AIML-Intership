import os
from dotenv import load_dotenv
from chattbot import ChatBot
from student_marks import print_student_summary


def main() -> None:
    load_dotenv()
    bot_name = os.getenv("BOT_NAME", "Assistant")

    bot = ChatBot(name=bot_name, history_file="chat_history.json")
    print(bot)
    print(bot.get_reply("Hello"))
    print(bot.get_reply("Can you check my records?"))
    bot.save_history()

    print_student_summary("students.csv")


if __name__ == "__main__":
    main()
