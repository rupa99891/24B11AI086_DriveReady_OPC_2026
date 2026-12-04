"""
Travel Assistant Telegram Bot
-----------------------------
A Telegram chatbot powered by Google's Gemini API.
It answers travel questions and helps users plan trips.

Required .env values:
    TELEGRAM_BOT_TOKEN=your_telegram_bot_token
    GEMINI_API_KEY=your_gemini_api_key

Optional:
    GEMINI_MODEL=gemini-2.5-flash
"""

import logging
import os
from typing import Dict, List

from dotenv import load_dotenv
from google import genai
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

if not TELEGRAM_BOT_TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN is missing in your .env file.")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing in your .env file.")

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_INSTRUCTION = """
You are TravelMate, a friendly and practical AI travel assistant.
Help users with:
- destination ideas based on interests and budget
- day-wise travel itineraries
- estimated budgets with clear assumptions
- packing lists and travel preparation
- local food, culture, attractions, and transport suggestions
- general visa and document guidance

Be clear, friendly, and concise. Ask one useful follow-up question when essential
details are missing. Never claim that you booked tickets, hotels, or visas.
Do not present estimates as guaranteed prices or schedules. Tell users to verify
current prices, opening hours, entry rules, and visa requirements with official
sources before making payments or travel decisions. Do not invent live availability.
"""

# In-memory conversation history, separated by Telegram user.
# History is cleared with /reset and is lost when the bot restarts.
user_histories: Dict[int, List[dict]] = {}
MAX_HISTORY_MESSAGES = 12


def build_prompt(history: List[dict], user_message: str) -> str:
    """Build a compact prompt using this user's recent conversation."""
    conversation = []
    for item in history:
        role = "User" if item["role"] == "user" else "TravelMate"
        conversation.append(f"{role}: {item['text']}")
    conversation.append(f"User: {user_message}")
    return (
        SYSTEM_INSTRUCTION
        + "\n\nConversation:\n"
        + "\n".join(conversation)
        + "\nTravelMate:"
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome = (
        "🌍 Welcome to TravelMate!\n\n"
        "I can help you plan trips, explore destinations, estimate budgets, "
        "prepare itineraries, and create packing lists.\n\n"
        "Try asking:\n"
        "• Plan a 3-day trip to Goa under ₹10,000.\n"
        "• Suggest peaceful places to visit in Andhra Pradesh.\n"
        "• What should I pack for a hill-station trip?\n\n"
        "Commands:\n"
        "/start - Start the bot\n"
        "/help - See what I can do\n"
        "/reset - Clear this chat's conversation memory\n"
        "/myid - Show your Telegram user ID"
    )
    await update.message.reply_text(welcome)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Ask me anything about travel planning. For a better itinerary, "
        "include your destination, starting city, travel dates or number of days, "
        "number of travellers, and approximate budget.\n\n"
        "Use /reset to start a fresh conversation."
    )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f"Your Telegram user ID: {update.effective_user.id}")


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_histories.pop(update.effective_user.id, None)
    await update.message.reply_text("🧹 Conversation memory cleared. Where would you like to travel?")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    user_id = update.effective_user.id
    user_message = update.message.text.strip()
    history = user_histories.setdefault(user_id, [])

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.TYPING,
    )

    try:
        prompt = build_prompt(history, user_message)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        answer = (response.text or "").strip()

        if not answer:
            answer = "I couldn't prepare an answer just now. Please try asking in a different way."

        history.extend(
            [
                {"role": "user", "text": user_message},
                {"role": "assistant", "text": answer},
            ]
        )
        user_histories[user_id] = history[-MAX_HISTORY_MESSAGES:]

        # Telegram messages have a length limit; send long answers in chunks.
        for start_index in range(0, len(answer), 4000):
            await update.message.reply_text(answer[start_index:start_index + 4000])

    except Exception:
        logger.exception("Failed to generate a TravelMate response")
        await update.message.reply_text(
            "Sorry, I couldn't connect to the AI service right now. "
            "Please check the API key/model configuration and try again."
        )


def main() -> None:
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("myid", myid))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("TravelMate Telegram Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
