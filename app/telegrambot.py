import requests
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL")
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_message = update.message.text
        chat_id = str(update.message.chat_id)

        print("Received from Telegram:", user_message)

        # ==============================
        # 1. Resume generation flow
        # ==============================
        if user_message.startswith("RESUME:"):
            try:
                body = user_message.replace("RESUME:", "").strip()

                if "JOB:" not in body or "INFO:" not in body:
                    await update.message.reply_text(
                        "Invalid format.\n\n"
                        "Use:\n"
                        "RESUME:\n"
                        "JOB:\n<job description>\n\n"
                        "INFO:\n<personal info>"
                    )
                    return

                job_part, info_part = body.split("INFO:", 1)
                job_description = job_part.replace("JOB:", "").strip()
                personal_info = info_part.strip()

                await update.message.reply_text("Generating resume, please wait...")

                response = requests.post(
                    f"{BACKEND_URL}/resume",
                    json={
                        "job_description": job_description,
                        "personal_info": personal_info
                    },
                    timeout=180
                )

                if response.status_code != 200:
                    await update.message.reply_text("Resume generation failed.")
                    return

                pdf_path = response.json().get("pdf")

                if not pdf_path or not os.path.exists(pdf_path):
                    await update.message.reply_text("Resume generated but file not found.")
                    return

                await update.message.reply_text("Resume generated. Sending PDF...")

                with open(pdf_path, "rb") as pdf_file:
                    await update.message.reply_document(
                        document=pdf_file,
                        filename="Resume.pdf"
                    )
                return

            except Exception as e:
                print("Resume error:", e)
                await update.message.reply_text("Error while generating resume.")
                return

        # ==============================
        # 2. Normal chat flow (existing)
        # ==============================
        response = requests.post(
            f"{BACKEND_URL}/chat",
            json={
                "message": user_message,
                "session_id": chat_id
            },
            timeout=120
        )

        reply = response.json()["reply"]
        await update.message.reply_text(reply)

    except Exception as e:
        print("ERROR:", e)
        await update.message.reply_text("Internal error")


def start_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    start_bot()
