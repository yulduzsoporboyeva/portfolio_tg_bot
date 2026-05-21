import telebot
import os
from dotenv import load_dotenv
from telebot import types

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'test', 'boshlash'])
def start(message):

    bot.send_message(
        message.chat.id,
        "Assalomu aleykum ✨Mening portfolio botimga xush kelibsiz 😊",
    )

bot.infinity_polling()