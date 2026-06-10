import os
import json
from dotenv import load_dotenv
from utils.skill_router import SkillRouter

load_dotenv()

# Load persona
with open("config/persona.txt", "r") as f:
    PERSONA = f.read()

# Load skills
with open("skills/skills.json", "r") as f:
    SKILLS = json.load(f)

router = SkillRouter(SKILLS)

def chat(user_input: str) -> str:
    skill = router.match(user_input)
    if skill:
        return f"[{skill['name'].upper()}] {skill['response']}"
    return "[EPS] No idea what you're trying to do. Try again."

def run_cli():
    print("EPS Agent 🚀 — Type 'exit' to quit\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("EPS: Bye. Don't lose money.")
            break
        response = chat(user_input)
        print(f"EPS: {response}\n")

def run_telegram():
    import telebot
    bot = telebot.TeleBot(os.getenv("TELEGRAM_BOT_TOKEN"))

    @bot.message_handler(func=lambda msg: True)
    def handle(msg):
        response = chat(msg.text)
        bot.reply_to(msg, response)

    print("EPS Telegram Bot running...")
    bot.polling()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "telegram":
        run_telegram()
    else:
        run_cli()
