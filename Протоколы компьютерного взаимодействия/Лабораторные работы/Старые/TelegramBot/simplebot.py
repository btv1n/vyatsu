import telebot

HELP = '''У меня есть система команд
        /ADD, если хотите добавить задачу,
        /SHOW, если хотите посмотреть задачи на день,
        /FIND, чтобы узнать день, на который запланирована задача.'''


def add_task(day, task):
    # запись новой задачи
    if day <= len(tasks) - 1:
        tasks[day].append(task)
    else:
        for i in range(len(tasks) - 1, day):
            tasks.append([])
        tasks[len(tasks) - 1].append(task)


def show_tasks(day):
    # просмотр задачи на заданный день
    text = ''
    if day <= len(tasks) - 1:
        for i in tasks[day]:
            text = text + '[] ' + i + '\n'
    else:
        text = 'Hа этот день нет планов'
    return text


def find_day(task):
    # определение в какой день запланирована задача
    flag = 0
    ans = ''
    for i in range(len(tasks)):
        for j in tasks[i]:
            if j == task:
                ans = 'Задача запланирована на день ' + str(i)
                flag = 1
                break
        if flag == 1:
            break
        else:
            ans = 'Такая задача не запланирована'
    return ans


tasks = []

# Помещаем токен, который получили ранее, в переменную.
token = '5753171744:AAGkMPEQEky9SrOnRNKFvIauXVI819h2ueA'
bot = telebot.TeleBot(token)  # Создаем переменную bot.


# Это объект. Внутри него уже есть функции, которые мы будем вызывать
@bot.message_handler(commands=['HELP'])
def help(message):
    bot.send_message(message.chat.id, HELP)


@bot.message_handler(commands=['FIND'])
def find(message):
    task = message.text.split()[1]
    res = find_day(task)
    bot.send_message(message.chat.id, res)


@bot.message_handler(commands=['ADD'])
def add(message):
    _, day, task = message.text.split(maxsplit=2)
    add_task(int(day), task)
    bot.send_message(message.chat.id, f'Задача {task} добавлена на дату {day}')


@bot.message_handler(commands=['SHOW'])
def print_(message):
    day = int(message.text.split()[1])
    res = show_tasks(day)
    bot.send_message(message.chat.id, res)


bot.polling(none_stop=True)
# Отправка запросов к серверам Telegram, используя токен бота.
