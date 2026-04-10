import telebot

bot = telebot.TeleBot("8626590911:AAEU47OiQK_0NNkGV6u7aMFfsrk6cbGeBeU")

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привіт!")

@bot.message_handler(func=lambda message: True) 
def echo_all(message):
    bot.send_message(message.chat.id, message.text)

bot.infinity_polling()