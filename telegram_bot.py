import os
import requests
from dotenv import load_dotenv
from telegram import Update, Bot
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = os.getenv("OWNER_ID")
BACKEND_URL = "https://your-backend-url.onrender.com/chat"

bot = Bot(token=BOT_TOKEN)

def start(update: Update, context: CallbackContext):
    update.message.reply_text("مرحبا! أنا RAZ GPT 🤖")

def chat(update: Update, context: CallbackContext):
    user_message = update.message.text
    telegram_id = str(update.message.from_user.id)
    username = update.message.from_user.username or update.message.from_user.first_name
    data = {"telegram_id": telegram_id, "username": username, "message": user_message}
    response = requests.post(BACKEND_URL, json=data).json()
    update.message.reply_text(response["response"])

updater = Updater(BOT_TOKEN, use_context=True)
updater.dispatcher.add_handler(CommandHandler("start", start))
updater.dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, chat))

updater.start_polling()
updater.idle()