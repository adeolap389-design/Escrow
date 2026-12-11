import logging
import os
import random

from telegram import BotCommand, InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO
)
log = logging.getLogger("edu-bot")

TOKEN = os.environ["BOT_TOKEN"]

ABOUT = "Short daily English vocabulary quizzes and lessons. Free to start, no sign-up needed."

DESCRIPTION = (
    "This bot helps you practice English vocabulary in just a few minutes a day.\n\n"
    "You can:\n"
    "• Take short quizzes on everyday words\n"
    "• See how many answers you got right\n\n"
    "Tap Start to try your first lesson for free. No sign-up needed."
)

# (word, correct meaning, wrong meaning 1, wrong meaning 2)
# Edit this list to change the topic. The correct meaning is always first.
QUESTIONS = [
    ("abundant", "more than enough", "very small", "hard to find"),
    ("reluctant", "unwilling to do something", "eager to help", "easy to see"),
    ("brief", "short in time or length", "very loud", "extremely old"),
    ("fragile", "easily broken", "very heavy", "full of colour"),
    ("generous", "happy to give and share", "afraid of change", "always late"),
    ("ancient", "very old", "brand new", "very fast"),
    ("curious", "eager to learn or know", "easily bored", "very tired"),
    ("essential", "absolutely necessary", "not important", "easy to forget"),
    ("modest", "not boastful about yourself", "extremely rich", "very noisy"),
    ("rapid", "very fast", "very quiet", "very cold"),
]

QUIZ_KB = InlineKeyboardMarkup([[InlineKeyboardButton("Take a quiz", callback_data="next")]])
NEXT_KB = InlineKeyboardMarkup([[InlineKeyboardButton("Next question", callback_data="next")]])

PRIVACY = (
    "Privacy policy\n\n"
    "This bot only uses your Telegram user ID to show your quiz results. "
    "Your score is kept in the bot's memory and is cleared when the bot restarts. "
    "We do not collect your phone number, location or messages, and we do not "
    "share any data with third parties.\n\n"
    "Telegram's standard privacy policy for bots also applies."
)


def lesson_text() -> str:
    lines = ["Welcome! Here is your first lesson: 5 everyday English words.\n"]
    for word, meaning, *_ in QUESTIONS[:5]:
        lines.append(f"{word} - {meaning}")
    lines.append("\nReady to practise? Tap the button below.")
    return "\n".join(lines)


async def send_question(message) -> None:
    qid = random.randrange(len(QUESTIONS))
    word, *options = QUESTIONS[qid]
    order = random.sample(range(3), 3)
    buttons = [
        [InlineKeyboardButton(options[i], callback_data=f"a:{qid}:{i}")] for i in order
    ]
    await message.reply_text(
        f'What does "{word}" mean?', reply_markup=InlineKeyboardMarkup(buttons)
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(lesson_text(), reply_markup=QUIZ_KB)


async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_question(update.message)


async def progress(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    stats = context.user_data.get("stats", {"answered": 0, "correct": 0})
    await update.message.reply_text(
        f"Questions answered: {stats['answered']}\nCorrect answers: {stats['correct']}"
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "This bot teaches English vocabulary with short quizzes.\n\n"
        "/start - first lesson\n"
        "/quiz - take a quick quiz\n"
        "/progress - see your results\n"
        "/privacy - privacy policy"
    )


async def privacy(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(PRIVACY)


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data == "next":
        await send_question(query.message)
        return

    if data.startswith("a:"):
        try:
            _, qid, choice = data.split(":")
            qid, choice = int(qid), int(choice)
            word, *options = QUESTIONS[qid]
        except (ValueError, IndexError):
            return
        stats = context.user_data.setdefault("stats", {"answered": 0, "correct": 0})
        stats["answered"] += 1
        if choice == 0:
            stats["correct"] += 1
            result = "Correct!"
        else:
            result = "Not quite."
        await query.edit_message_text(
            f'"{word}" means: {options[0]}\n\n{result}', reply_markup=NEXT_KB
        )


async def post_init(app: Application) -> None:
    try:
        await app.bot.set_my_commands(
            [
                BotCommand("start", "Begin your first lesson"),
                BotCommand("quiz", "Take a quick quiz"),
                BotCommand("progress", "See your results"),
                BotCommand("help", "How this bot works"),
                BotCommand("privacy", "Read the privacy policy"),
            ]
        )
        await app.bot.set_my_short_description(ABOUT)
        await app.bot.set_my_description(DESCRIPTION)
    except Exception:
        log.exception("Could not set bot profile text; set it in BotFather instead.")


def main() -> None:
    app = Application.builder().token(TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CommandHandler("progress", progress))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("privacy", privacy))
    app.add_handler(CallbackQueryHandler(on_button))
    log.info("Bot starting")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
