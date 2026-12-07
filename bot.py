import os
import random
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ==============================
# CONFIGURATION
# ==============================

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)

# ==============================
# EDUCATIONAL CONTENT
# ==============================

LESSONS = {
    "math": {
        "title": "Mathematics",
        "content": (
            "📐 MATHEMATICS LESSON\n\n"
            "Topic: Simple Algebra\n\n"
            "Algebra uses letters to represent unknown numbers.\n\n"
            "Example:\n"
            "x + 5 = 12\n\n"
            "Subtract 5 from both sides:\n"
            "x = 12 - 5\n"
            "x = 7\n\n"
            "Answer: x = 7\n\n"
            "Keep practicing!"
        ),
    },
    "english": {
        "title": "English",
        "content": (
            "📖 ENGLISH LESSON\n\n"
            "Topic: Parts of Speech\n\n"
            "A noun names a person, place, animal, "
            "or thing.\n\n"
            "Examples:\n"
            "• Teacher\n"
            "• School\n"
            "• Dog\n"
            "• Book\n\n"
            "A verb expresses an action or state.\n\n"
            "Examples: run, write, think, sleep."
        ),
    },
    "biology": {
        "title": "Biology",
        "content": (
            "🧬 BIOLOGY LESSON\n\n"
            "Topic: The Cell\n\n"
            "The cell is the basic structural "
            "and functional unit of life.\n\n"
            "Important cell parts:\n\n"
            "• Nucleus: Controls cell activities.\n"
            "• Cytoplasm: Where many reactions occur.\n"
            "• Cell membrane: Controls what enters "
            "and leaves the cell.\n"
            "• Mitochondria: Release energy "
            "through cellular respiration."
        ),
    },
    "chemistry": {
        "title": "Chemistry",
        "content": (
            "🧪 CHEMISTRY LESSON\n\n"
            "Topic: Elements and Compounds\n\n"
            "An element contains one type of atom.\n\n"
            "Examples:\n"
            "• Oxygen (O)\n"
            "• Hydrogen (H)\n"
            "• Iron (Fe)\n\n"
            "A compound contains two or more "
            "different elements chemically combined.\n\n"
            "Example: Water (H₂O) contains "
            "hydrogen and oxygen."
        ),
    },
    "physics": {
        "title": "Physics",
        "content": (
            "⚡ PHYSICS LESSON\n\n"
            "Topic: Speed\n\n"
            "Speed is the distance travelled "
            "per unit of time.\n\n"
            "Formula:\n"
            "Speed = Distance / Time\n\n"
            "Example:\n"
            "Distance = 100 metres\n"
            "Time = 20 seconds\n\n"
            "Speed = 100 / 20\n"
            "Speed = 5 m/s"
        ),
    },
}

FACTS = [
    "🧠 The human brain contains billions of neurons.",
    "🌍 Earth revolves around the Sun.",
    "🧪 Water is made up of hydrogen and oxygen.",
    "📐 A triangle has three sides.",
    "🌱 Plants use photosynthesis to make food.",
    "⚡ Lightning is a natural electrical discharge.",
    "📚 Reading regularly can improve vocabulary.",
    "🔬 Cells are the basic units of life.",
]

STUDY_TIPS = [
    "📚 Study in short, focused sessions.",
    "📝 Write down important points in your own words.",
    "🧠 Practice recalling what you have learned.",
    "⏰ Create a simple daily study timetable.",
    "📖 Review your notes regularly.",
    "🎯 Set a small learning goal for each day.",
    "✍️ Practice questions after each lesson.",
]

QUIZ_QUESTIONS = [
    {
        "question": "What is 5 + 7?",
        "options": ["10", "12", "14", "15"],
        "answer": 1,
        "explanation": "5 + 7 = 12.",
    },
    {
        "question": "Which organelle releases energy in a cell?",
        "options": ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"],
        "answer": 2,
        "explanation": "Mitochondria release energy through cellular respiration.",
    },
    {
        "question": "What is the chemical symbol for oxygen?",
        "options": ["Ox", "O", "Oy", "Og"],
        "answer": 1,
        "explanation": "Oxygen has the chemical symbol O.",
    },
    {
        "question": "What is the formula for speed?",
        "options": [
            "Time × Distance",
            "Distance / Time",
            "Time / Distance",
            "Distance + Time",
        ],
        "answer": 1,
        "explanation": "Speed = Distance divided by Time.",
    },
    {
        "question": "Which word is a noun?",
        "options": ["Quickly", "Run", "School", "Beautiful"],
        "answer": 2,
        "explanation": "School is a noun because it names a place.",
    },
]

# ==============================
# MAIN MENU
# ==============================

def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("📐 Mathematics", callback_data="math"),
            InlineKeyboardButton("📖 English", callback_data="english"),
        ],
        [
            InlineKeyboardButton("🧬 Biology", callback_data="biology"),
            InlineKeyboardButton("🧪 Chemistry", callback_data="chemistry"),
        ],
        [
            InlineKeyboardButton("⚡ Physics", callback_data="physics"),
        ],
        [
            InlineKeyboardButton("🧠 Daily Facts", callback_data="facts"),
            InlineKeyboardButton("📝 Daily Quiz", callback_data="quiz"),
        ],
        [
            InlineKeyboardButton("🎯 Study Tips", callback_data="tips"),
        ],
        [
            InlineKeyboardButton("ℹ️ About", callback_data="about"),
            InlineKeyboardButton("❓ Help", callback_data="help"),
        ],
    ]

    return InlineKeyboardMarkup(keyboard)


# ==============================
# START COMMAND
# ==============================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    user = update.effective_user

    welcome = (
        f"👋 Hello {user.first_name}!\n\n"
        "Welcome to EduLearn Assistant 🎓\n\n"
        "Your educational companion for learning "
        "and practicing different subjects.\n\n"
        "📚 Choose a subject below to begin.\n\n"
        "Let's learn something new today!"
    )

    await update.message.reply_text(
        welcome,
        reply_markup=main_menu(),
    )


# ==============================
# HELP COMMAND
# ==============================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    text = (
        "❓ HOW TO USE EDULEARN ASSISTANT\n\n"
        "/start - Open the main menu\n"
        "/help - Display help information\n"
        "/quiz - Start a quiz\n"
        "/facts - Get an educational fact\n"
        "/tips - Get a study tip\n\n"
        "You can also use the buttons "
        "in the main menu."
    )

    await update.message.reply_text(text)


# ==============================
# QUIZ
# ==============================

async def send_quiz(
    chat_id: int,
    context: ContextTypes.DEFAULT_TYPE,
):
    question = random.choice(QUIZ_QUESTIONS)

    context.user_data["quiz_question"] = question

    buttons = []

    for index, option in enumerate(question["options"]):
        buttons.append([
            InlineKeyboardButton(
                option,
                callback_data=f"answer_{index}",
            )
        ])

    await context.bot.send_message(
        chat_id=chat_id,
        text=f"📝 QUIZ TIME!\n\n{question['question']}",
        reply_markup=InlineKeyboardMarkup(buttons),
    )


# ==============================
# CALLBACK HANDLER
# ==============================

async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    query = update.callback_query

    await query.answer()

    data = query.data

    # SUBJECT LESSONS
    if data in LESSONS:
        lesson = LESSONS[data]

        keyboard = [
            [
                InlineKeyboardButton(
                    "🏠 Main Menu",
                    callback_data="menu",
                )
            ]
        ]

        await query.edit_message_text(
            lesson["content"],
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    # DAILY FACT
    elif data == "facts":
        fact = random.choice(FACTS)

        await query.edit_message_text(
            f"🌟 DAILY EDUCATIONAL FACT\n\n{fact}",
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "🔄 Another Fact",
                        callback_data="facts",
                    )
                ],
                [
                    InlineKeyboardButton(
                        "🏠 Main Menu",
                        callback_data="menu",
                    )
                ],
            ]),
        )

    # STUDY TIP
    elif data == "tips":
        tip = random.choice(STUDY_TIPS)

        await query.edit_message_text(
            f"🎯 STUDY TIP\n\n{tip}",
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "🔄 Another Tip",
                        callback_data="tips",
                    )
                ],
                [
                    InlineKeyboardButton(
                        "🏠 Main Menu",
                        callback_data="menu",
                    )
                ],
            ]),
        )

    # QUIZ
    elif data == "quiz":
        await send_quiz(
            query.message.chat_id,
            context,
        )

    # QUIZ ANSWERS
    elif data.startswith("answer_"):
        question = context.user_data.get("quiz_question")

        if not question:
            await query.edit_message_text(
                "Quiz expired. Please start another quiz."
            )
            return

        selected = int(data.split("_")[1])

        correct = question["answer"]

        if selected == correct:
            result = "🎉 Correct! Well done!"
        else:
            result = (
                f"❌ Not quite.\n\n"
                f"Correct answer: "
                f"{question['options'][correct]}"
            )

        result += f"\n\n💡 {question['explanation']}"

        context.user_data.pop("quiz_question", None)

        await query.edit_message_text(
            result,
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "🔄 Try Another Quiz",
                        callback_data="quiz",
                    )
                ],
                [
                    InlineKeyboardButton(
                        "🏠 Main Menu",
                        callback_data="menu",
                    )
                ],
            ]),
        )

    # ABOUT
    elif data == "about":
        await query.edit_message_text(
            "🎓 ABOUT EDULEARN ASSISTANT\n\n"
            "EduLearn Assistant is an educational "
            "Telegram bot designed to help learners "
            "study different subjects.\n\n"
            "Our subjects include Mathematics, "
            "English, Biology, Chemistry, and Physics.\n\n"
            "Learn. Practice. Improve.",
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "🏠 Main Menu",
                        callback_data="menu",
                    )
                ]
            ]),
        )

    # HELP
    elif data == "help":
        await query.edit_message_text(
            "❓ HELP\n\n"
            "Choose a subject to read a lesson.\n"
            "Use Daily Quiz to practice.\n"
            "Use Daily Facts for interesting "
            "educational information.\n"
            "Use Study Tips to improve your learning.",
            reply_markup=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "🏠 Main Menu",
                        callback_data="menu",
                    )
                ]
            ]),
        )

    # MAIN MENU
    elif data == "menu":
        await query.edit_message_text(
            "🎓 EDULEARN ASSISTANT\n\n"
            "Choose what you would like to learn:",
            reply_markup=main_menu(),
        )


# ==============================
# ERROR HANDLER
# ==============================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE,
):
    logger.error(
        "An error occurred:",
        exc_info=context.error,
    )


# ==============================
# MAIN FUNCTION
# ==============================

def main():
    if not TOKEN:
        raise ValueError(
            "BOT_TOKEN is missing. "
            "Please add it to Railway Variables."
        )

    application = (
        Application.builder()
        .token(TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CommandHandler("help", help_command)
    )

    application.add_handler(
        CommandHandler(
            "quiz",
            lambda update, context: send_quiz(
                update.effective_chat.id,
                context,
            ),
        )
    )

    application.add_handler(
        CommandHandler(
            "facts",
            lambda update, context: update.message.reply_text(
                random.choice(FACTS)
            ),
        )
    )

    application.add_handler(
        CommandHandler(
            "tips",
            lambda update, context: update.message.reply_text(
                random.choice(STUDY_TIPS)
            ),
        )
    )

    application.add_handler(
        CallbackQueryHandler(button_handler)
    )

    application.add_error_handler(error_handler)

    logger.info("EduLearn Assistant is starting...")

    application.run_polling(
        drop_pending_updates=True
    )


if __name__ == "__main__":
    main()
