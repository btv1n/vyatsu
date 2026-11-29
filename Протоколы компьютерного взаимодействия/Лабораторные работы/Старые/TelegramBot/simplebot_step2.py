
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

while True:
    command = input("Введите команду ")
    if command == 'ADD':
        num, task = input("Введите день и задачу ").split()
        add_task(int(num), task)
    elif command == 'SHOW':
        num = int(input("Введите день "))
        print(show_tasks(num))
    elif command == 'FIND':
        task = (input("Введите задачу "))
        print(find_day(task))
    elif command == 'END':
        break
    else:
        print('Такой команды нет')
