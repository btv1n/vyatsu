import telebot
#Помещаем токен, который получили ранее, в переменную.
token = '5753171744:AAGkMPEQEky9SrOnRNKFvIauXVI819h2ueA'
bot = telebot.TeleBot(token)
#Создаем переменную bot.
#Это объект. Внутри него уже есть функции, которые мы будем вызывать
@bot.message_handler(content_types = ["text"])
#Регистрация функции обработчика сообщений типа «текст»
#Указывает, какие именно сообщения будет обрабатывать определяемая дальше функция.
def echo(message):
#Определение функции echo, принимающей один параметр – сообщение.
    bot.send_message(message.chat.id, message.text)
#Тело функции. Отправляем сообщение в тот же чат, откуда получили (message.chat.id)
#с тем же текстом (message.text).
bot.polling(none_stop = True)
#Отправка запросов к серверам Telegram, используя токен бота.