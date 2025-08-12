import telebot

TOKEN = "8365960631:AAHjdIhBuJZoYIa-2rpZE08yQUkB79Diyd4"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Здравствуйте! Это бот гостиницы Навруз.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

print("Бот запущен...")
bot.polling(none_stop=True)
