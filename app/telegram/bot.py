import requests
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

BACKEND_URL = os.getenv("BACKEND_URL")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if "::" not in text:
        await update.message.reply_text(
            "Send message as:\nJOB_DESCRIPTION :: PERSONAL_INFO"
        )
        return

    jd, pi = text.split("::", 1)

    res = requests.post(
        f"{BACKEND_URL}/resume",
        json={
            "job_description": jd.strip(),
            "personal_info": pi.strip()
        }
    )

    await update.message.reply_text("Resume generated successfully.")

def start_bot():
    app = Application.builder().token(os.getenv("TELEGRAM_BOT_TOKEN")).build()
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    app.run_polling()
