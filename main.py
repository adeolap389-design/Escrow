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

# (word, correct meaning, wrong meaning 1, wrong
