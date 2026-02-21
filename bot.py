from config import *
import telebot
from logic import *
from config import *
import os




bot = telebot.TeleBot(API_TOKEN)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
 👋 Привет! Я бот, который генерирует картинки!\n
    Отправь мне текст — и я сгенерирую картинку 🎨
                 
""")


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    prompt = message.text
    status_message = bot.send_message(
        message.chat.id,
        "🎨 Генерирую картинку..."
    )
    try:
        bot.send_chat_action(message.chat.id, "typing")
        generate_image(prompt)

        with open("image.jpg", "rb") as photo:
            bot.send_photo(message.chat.id, photo)
        os.remove("image.jpg")

        bot.delete_message(message.chat.id, status_message.message_id)


    except Exception as e:
        bot.send_message(message.chat.id, f"Произошла ошибка: {str(e)}")
    bot.reply_to(message, f"Ваш промт: {prompt}")



bot.infinity_polling()
