# print("Pavel")
# print(14)
# print(10 ** 3)
# print(10 % 3)

# number = 10
# print(number*5)

# number2 = 7
# print(number + number2)

# message = "«Я изучаю программирование»"
# print(message)

# product = input("Введи продукт: ")
# money = int(input("Введи цену продукта: "))

# print("Сегодня скидки!")
# print("Вы купили", product, "за", money - 10, "рублей")

# print("Сегодня скидки!")
# print(f"Вы купили {product} за {money - 10} рублей")

# product = input()
# price = int(input())
# print(price)

# gets hour
# hour = int(input('Какой сейчас час? '))
# gets day
# day = int(input('Какой сейчас день? '))
# gets month
# month = int(input('Какой сейчас месяц? '))
# gets year
# year = int(input('Какой сейчас год? '))
# displays information
# print('Сейчас', hour, 'часов', day, 'число', month, 'месяц', year,'год')

# import time

# def typing_test():
#     # Текст, который нужно набрать
#     text_to_type = "Это пример текста для проверки скорости печати на Python без Pygame."
#     print(f"Наберите этот текст: {text_to_type}")

#     # Ждем, пока пользователь не будет готов начать
#     input("Нажмите Enter, чтобы начать...")

#     # Замеряем время начала
#     start_time = time.time()

#     # Получаем ввод пользователя
#     typed_text = input("Начинайте набирать: ")

#     # Замеряем время окончания
#     end_time = time.time()

#     # Рассчитываем разницу во времени
#     elapsed_time = end_time - start_time

#     # Рассчитываем количество символов
#     char_count = len(text_to_type)

#     # Рассчитываем количество слов (примерно)
#     word_count = char_count / 5

#     # Конвертируем время в минуты
#     time_in_minutes = elapsed_time / 60

#     # Рассчитываем скорость (WPM)
#     if time_in_minutes > 0:
#         wpm = word_count / time_in_minutes
#         print(f"\nВаша скорость печати: {wpm:.2f} слов в минуту")
#     else:
#         print("\nНе удалось рассчитать скорость: время ввода слишком мало.")

# # Запускаем тест
# typing_test()

# a = int(11.11)
# print(a)

# a1 = int(5.99999)
# print(a1)

# var = float(input())
# print(var)

# a = 11

# a = str(a)

# b = float(input())

# print(type(b))

# c = "Привет "
# d = "мир"

# print(c + d)

# numbers = "0 1 2 3 4 5 6 7 8 9"
# letters = "Я программист!"
# print(numbers, letters)

# a = "hello"
# b = 5
# c = a * b
# print(c)

# a = int(float(input()))
# print(a)

# temp = "30" or "15"
# if temp == "30" :
#     print("На улице жарко")

# else :
#     print("На улице прохладно")

# money = int(input())
# if money >= 35 :
#   print("Пирожок куплен")

# ticket = input()

# if ticket == "Сочи" :
#   print("Проходите на поезд")

# if ticket != "Сочи" :
#   print("Ваш поезд ушёл 22 часа назад")

# temp = 30

# if temp > 30 :
#   print("На улице жарко")

# if temp < 30 :
#   print("На улице прохладно")

# print(temp < 30)

# is_raining = True

# if is_raining:
#   print("Идём в магазин")


# is_open = True

# days = int(input())

# if is_open:
#     print("Магазин открыт!")
#     days = days + 1

# print("Количество дней: ", days)


# password = int(input())
# true_password = 123456

# if password == true_password :
#     print("Вход выполнен")
# else :
#     print("Неверный пароль")


# user_input = input()

# if user_input == "superuser":
#     print("Вам доступны права суперпользователя")
# else:
#   print("Вам доступны права обычного пользователя")


# money = int(input())
# if money >= 35:
#     print("Оплата прошла успешно")
#     money = money - 35
# else:
#     print("Недостаточно средств")

# print(f"Осталось:  {money}")


# a = "abc"
# b = "a" in a
# b = a.index("b")
# print(a[2])

# x = "абракадабра"
# print(x[-1])
# print(x[-2])
# print(x[-5])
# print(x[-8])

# letters = 'abcdefghijklmnopqrstuvwxyz'
# print(letters.index("p"))
# print(letters.index("y"))
# print(letters.index("t"))
# print(letters.index("h"))
# print(letters.index("o"))
# print(letters.index("n"))


# a = "абракадабра"
# b = a.lower()
# c = a.upper()
# d = len(a)
# print(a, b, c, d)

# line_1 = "Python"
# line_2 = "Java"
# line_3 = "Go"
# length1 = len(line_1)
# length2 = len(line_2)
# length3 = len(line_3)
# average_length = (length1 + length2 + length3) / 3
# print(f"Средняя длина равна: {average_length:.2f}")


# a = "абракадабра"
# b = a.count("а")
# print(b)

# a = "Привет, как дела?"
# b = a.count("привет")
# print(b)


# story = "Ехал Грека через реку, видит Грека - в реке рак. Сунул Грека руку в реку, рак за руку Греку - цап!"
# old = input("Введите слово, которое нужно заменить: ")
# new = input("Введите слово-заменитель: ")
# new_story = story.replace(old, new)
# print(new_story)


# message = "Делать зарядку нужно каждую неделю!"
# new_message = message.replace("каждую неделю", "каждый день")

# value = "12-08-2024"
# a = "АБРАКАДАБРА"
# c = value[3:-1]
# print(c)
# c = value[3:7]
# print(c)
# c = value[-5:3]
# print(c)
# c = value[1:5:2]
# print(c)
# c = value[::-1]
# print(c)
# c = value[:5:2]
# print(c)
# c = value[1::2]
# print(c)

# a = "Привет, я изучаю Python!"
# b = a.index("P")
# print(b)

# word = input()
# word2 = word[0:0:-1]
# print(word[::-1])


# print("Меню:")
# print("1. Шаверма")
# print("2. Шаурма")
# print("3. Фалафель")
# print("4. Самса")

# food_number = input("Введите номер блюда, которое хотите заказать: ")

# if food_number == "1":
#   print("Вы заказали шаверму!")
# elif food_number == "2":
#   print("Вы закзали шаурму!")
# elif food_number == "3":
#   print("Вы заказали фалфаль!")
# elif food_number == "4":
#   print("Вы заказали самсу!")
# else :
#   print("Блюда с таким номером нет.")


# order_cost = 250 # стоимость заказа
# discount_cost = 1 # множитель скидки. Если 1, то платят полную стоимость, если 0, то не платят ничего.

# age = int(input("Введите свой возраст: "))

# if age < 18:
#   discount_cost = 0.05
# elif age < 30:
#   discount_cost = 0.15
# elif age < 60:
#   discount_cost = 0.25
# elif age < 100:
#   discount_cost = 0.5

# print("Стоимость заказа со скидкой:", order_cost - order_cost * discount_cost)


# a = int(input())
# b = int(input())

# if a > b:
#   print(a)
# elif a < b:
#   print(b)
# else:
#   print("Числа равны")

# var1 = 2
# while var1 < 100:
#     var1 = var1 ** 2
# print(var1)
# var3 = var2 % 2
# if var1 * var3 == var2 or var1 == var3 == 0:
#   print(1)
# elif var1 ** var3 == var2 ** var3:
#   print(2)
# else:
#   print(0)


# login = input("Введите логин: ")
# mail = input("Введите почту: ")
# telephone = input("Введите номер телефона: ")
# password = input("Введите пароль: ")

# if len(password) >= 6 and telephone[0] == 8 or +7 and len(telephone) > 10 and "@" in mail and "." in mail:
#   print("Пароль,номер телефона и почта введены верно")
# # elif len(password) > 6 and telephone[0] == 8 or +7 and len(telephone) < 10:
# #   print("Пароль введен верно, но номер телефона неверный")
# else:
#   print("Пароль почта или телефон введены неверно")


# password = input("Введите пароль: ")
# if password == "kcksanvjb67":
#   print("Добро пожаловать")
# elif password == "":
#   print("Попробуй ещё раз")
# else:
#   print("Доступ запрещён")


# day = 1

# while day <= 30:
#     print(f"Я перевернул календарь, а там {day} сентября")
#     day = day + 1
# print("Сентябрь закончился")


# count = 1

# while count < 100:
#     count = count + 3
#     print(count)


# import random

# number = 1

# print("Попробуй угадать число от 0 до 5!")

# user_number = int(input("Введи число: "))

# attempts = 1

# while user_number != number and attempts < 3:
#     print("Не угадал")
#     attempts += 1
#     user_number = int(input("Введи число: "))

# if user_number == number:
#     print("Это верно, я загадал число", number)
#     print("Ты выиграл!")
# else:
#      print("Ты проиграл!")


# true_login = "sky@gmail.com"

# true_password = "12345"

# user_login = input("Введите логин: ")
# user_password = input("Введите пароль: ")

# if user_login == true_login and user_password == true_password:
#     print("Вы вошли в систему")
# else:
#     print("Логин или пароль неверный")


# a = 0
# b = 11

# while a < b:
#     a += 1
#     b -= 1
# print(b-a)


# import random
# user_input = input("1 - камень, 2 - ножницы, 3 - бумага: ")
# computer_input = random.randint(1, 3)
# if user_input == "1" and computer_input == 2:
#     print("Вы выиграли!")
# elif user_input == "2" and computer_input == 3:
#     print("Вы выиграли!")
# elif user_input == "3" and computer_input == 1:
#     print("Вы выиграли!")
# elif user_input == computer_input:
#     print("Ничья!")
# else :
#     print("Вы проиграли!")

# N = 12345
# count = 0
# total_sum = 0

# while N > 0:
#     digit = N % 10  # Извлекаем последнюю цифру
#     total_sum += digit  # Добавляем к сумме
#     count += 1  # Увеличиваем счетчик
#     N //= 10  # Удаляем последнюю цифру
# print(total_sum, count)


# login = input("Введите логин: ")
# password = int(input("Введите пароль: "))
# while len(login) < 5 and password < 5:
#     print("Логин или пароль неверный")
#     login = input("Введите логин: ")
#     password = int(input("Введите пароль: "))
# print("Вы вошли в систему успешно")


# for i in range(0, 15):
#   print("Купи слона!")


# total_sum = 1
# for i in range(101):
#   if i % 2 == 0:
#     total_sum += i
# print(total_sum)


# total_sum = 1
# for i in range(5, 16):
#   total_sum *= i
# print(total_sum)


# a = int(input())
# b = int(input())
# for i in range(a, b + 1):
#   print(a)
#   if a <= b :
#     a += 1
#   elif a == b:
#     break
#   else:
#     print("a должно быть меньше b")
#     break


# number = int(input())
# sum = 0
# for i in range(0, number, 3):
#   if i > 0 and number > 0:
#     sum = number // 3 * (3 + (number // 3) * 3) / 2
# print(sum)
# print(number // 3)


# number = int(input("Введите число: "))
# total_sum = 0
# for i in range(1, number + 1):
#     term = i ** i
#     if i % 2 == 1:  # Нечетное число
#         total_sum += term
#     else:  # Четное число
#         total_sum -= term
# print(total_sum)

# Числа фибоначчи до числа большего чем a
# a = int(input("Введите количество чисел: "))
# if a <= 0:
#   print("Пожалуйста, введите положительное число")
#   exit()

# b = 0
# c = 1

# # Выводим первое число
# print("1")

# for i in range(a):
#   if c <= a:
#     b, c = c, b + c
#     print(c)
#   else:
#     break


# def max_items(n):
#   k = (n + 1) // 3
#   return k**2 + (n - k) * (n - k + 1) // 2

# n = int(input())
# print(max_items(n))


# a = int(input())
# b = int(input())
# c = 1 / 1
# d = 0
# e = 1
# for i in range(1, a + 1):
#   if 1 / i * e <= a ** b / b:
#     c = 1 / i * e
#     d = a ** i * c
#     e += 1
#   else:
#     break
# print(d)


# n = int(input("Введите натуральное число N: "))
# x = float(input("Введите вещественное число X: "))

# # Инициализация
# s = 1    # Начальная сумма
# p = 1    # Начальное произведение

# # Вычисление суммы ряда
# for i in range(1, n + 1):
#     p *= x / i    # Обновление произведения
#     s += p        # Добавление к сумме

# # Вывод результата
# print(f"Сумма ряда = {s}")


# months = [
# 'январь', 'февраль', 'март', 'апрель',
# 'май', 'июнь', 'июль', 'август',
# 'сентябрь', 'октябрь', 'ноябрь', 'декабрь'
# ]

# # Продолжи решение ниже:
# winter = months[0] + months[-1:]
# spring = months[2:5] # Пример решения
# summer = ...
# autumn = ...


# items = []		# Создание пустого списка
# a = 0
# while True:
#   if a != "":
#     a = input("Введите элемент списка: ")
#     items.append(a)
#   elif a == "":
#     items.pop()
#     print(items) 	# Вывод списка на экран
#     break


# deals = [
#   'погулять с друзьями',
#   'почитать новости и сцепиться с кем-нибудь в комментах',
#   'почитать книжку',
#   'рассмотреть потолок',
#   'поиграть в Brawl stars',
#   'помыть посуду',
#   'сказать родителям, что заболел',
#   'залипнуть в летсплеях по роблоксу',
# ]

# # Допиши код везде, где стоит "..."

# while True:
#   a = input()
#   if a == '':
#     break
#   else:
#     a = int(a)
#     a -= 1
#     del deals[a]

# print(deals)


# deals = [
#   'погулять с друзьями',
#   'почитать новости и сцепиться с кем-нибудь в комментах',
#   'почитать книжку',
#   'рассмотреть потолок',
#   'поиграть в Brawl stars',
#   'помыть посуду',
#   'сказать родителям, что заболел',
#   'залипнуть в летсплеях по роблоксу',
#   'покормить кота'
# ]
# # Напиши решение ниже

# for deal in deals:
#   print(f"Не делать уроки, а {deal} ")


# deals = [
#   'погулять с друзьями',
#   'почитать новости и сцепиться с кем-нибудь в комментах',
#   'почитать книжку',
#   'рассмотреть потолок',
#   'поиграть в Brawl stars',
#   'помыть посуду',
#   'сказать родителям, что заболел',
#   'залипнуть в летсплеях по роблоксу',
#   'покормить кота'
# ]

# new_deals = []
# for deal in deals:
#   a = input()
#   if a == "да":
#     print(f"{deal} - сделано")
#   elif a == "нет":
#     print(f"{deal} - не сделано")
#     new_deals.append(deal)

# N = int(input())
# odd_numbers = [2 * i + 1 for i in range(N)]
# print(odd_numbers)


# recipe = []
# while True:
#   a = input()
#   if a == "":
#     break
#   elif "лук" in a:
#     a = a.replace("лук", "")
#   else:
#     recipe.append(a)

# print(*recipe)


# Код ниже  - подсказка, с чего можно начать.
# Если он тебе не понятен - смело удаляй.
# white_list = []
# answers = []

# while True:
#     white_request = input('Разрешенный запрос: ')
#   # Продолжи решение тут
#     if white_request == '':
#       continue
#     else:
#       white_list.append(white_request)


# print(*white_list)
# print(*answers)


# answer = input('Запрос: ')
# if answer in white_list:
#   answers.append(answer)
# elif answer == '':
#   break
# else:
#   print("доступ запрещен")


# white_list = []
# print("Введите пункты белого списка (оставьте строку пустой для завершения ввода):")
# while True:
#     item = input()
#     if item == "":
#         break
#     else:
#       white_list.append(item)

# # Сбор запросов
# requests = []
# print("\nВведите запросы (оставьте строку пустой для завершения ввода):")
# while True:
#     request = input()
#     if request == "":
#         break
#     elif request in white_list:
#       requests.append(request)
# for request in requests:
#     print(request)


# numbers = []

# # Заполняем список 4 числами с помощью цикла
# for i in range(4):
#   num = float(input(f"Введите число {i+1}: "))  # преобразуем ввод в число с плавающей точкой
#   numbers.append(num)

# # Выводим введенные числа для проверки
# print("\nВы ввели следующие числа:")
# for i, num in enumerate(numbers):
#   print(f"Число {i+1}: {num}")

# # Вычисляем среднее арифметическое
# average = sum(numbers) / len(numbers)

# # Выводим результат
# print(f"\nСреднее арифметическое чисел: {average}")


# # Создаем пустой список
# numbers = []

# # Вводим количество элементов списка
# n = int(input("Введите количество элементов списка: "))

# # Заполняем список числами, введенными пользователем
# for i in range(n):
#     num = int(input(f"Введите {i+1}-й элемент списка: "))
#     numbers.append(num)

# # Находим максимальное число в списке
# max_number = max(numbers)

# # Выводим результат
# print(f"Максимальное число в списке: {max_number}")


# project 3

# import os
# import random
#
# clear = lambda: os.system('cls')
#
# print("Привет! Я загадал слово, твоя задача - угадать его по буквам.")
# input("Нажмите Enter, чтобы продолжить*")
# clear()
# print("Поехали")
#
# words = ["питон", "программирование", "компьютер", "интернет", "робот", "машина", "книга", "телефон", "дом", ]
# word = random.choice(words)
#
# letters = []
# isWin = True
# hp = 10
#
# while hp > 0:
#     isWin = True
#
#     for symb in word:
#         if symb in letters:
#             print(symb, end=" ")
#         else:
#             print("*", end=" ")
#             isWin = False
#     print()
#
#     if isWin:
#         print("Ты угадал, молодец!")
#         break
#
#     letter = input("Введите букву: ")
#     letters.append(letter)
#     clear()
#
#     if letter not in word:
#         hp -= 1
#         print(f"Осталось попыток:, {hp}")
#
# if hp == 0:
#     print("Ты проиграл! У тебя закончилось количество попыток.")




# class Car:
#     def __init__(self, model, year, engine_running=False):
#         self.model = model
#         self.year = year
#         self.engine_running = engine_running
#
#
#     def start_engine(self):
#         if self.engine_running:
#             print("Engine started")
#         else:
#             self.engine_running = True
#             print("Engine started")
#
#
#     def stop_engine(self):
#         if self.engine_running:
#             print("Engine stopped")
#             self.engine_running = False
#         else:
#             self.engine_running = False
#
#
#     def display_info(self):
#         print(f"Model: {self.model}, Year: {self.year}, Engine Running: {'yes' if self.engine_running else 'no'}")






#############################################################################################################


serials_db = [ { "title": "Chronicles of the Galaxy", "genre": "Adventure", "seasons": 5, "rating": 8 }, { "title": "Mystery Island", "genre": "Fantasy", "seasons": 3, "rating": 9 }, { "title": "Epic Quest", "genre": "Fantasy", "seasons": 4, "rating": 7 }, { "title": "Crime Files", "genre": "Crime Drama", "seasons": 6, "rating": 5}, { "title": "Medical Miracles", "genre": "Medical Drama", "seasons": 2, "rating": 8 }, { "title": "Time Travelers", "genre": "Adventure", "seasons": 4, "rating": 8 }, { "title": "Comedy Central", "genre": "Comedy", "seasons": 7, "rating": 9 } ]

def display_show(show):
    print(f"Title: {show['title']}")
    print(f"Genre: {show['genre']}")
    print(f"Seasons: {show['seasons']}")
    print(f"Rating: {show['rating']}")
    print("-" * 40)


def search_by_genre(genre):
    genre = input("Enter the genre to search for: ").strip()

    found_shows = []

    for row in serials_db:
        if row["genre"].lower() == genre.lower():
            found_shows.append(row)

    if found_shows:
        print(f"\nFound {len(found_shows)} TV show(s) in the '{genre}' genre:\n")
        for show in found_shows:
            display_show(show)
    else:
        print(f"\nNo TV shows found in the '{genre}' genre.")


def search_by_rating(rating):
    try:
        rating = float(input("Enter the rating to search for: ").strip())

        found_shows = []
        for show in serials_db:
            if show["rating"] == rating:
                found_shows.append(show)

        if found_shows:
            print(f"\nFound {len(found_shows)} TV show(s) with rating {rating}:\n")
            for show in found_shows:
                display_show(show)
        else:
            print(f"\nNo TV shows found with rating {rating}.")
    except ValueError:
        print("Invalid rating. Please enter a number.")


def display_all_shows():
    print(f"\nAll TV shows in the database ({len(serials_db)} total):\n")
    for show in serials_db:
        display_show(show)


def main():
    while True:
        print("\n" + "=" * 50)
        print("TV SHOWS DATABASE")
        print("=" * 50)
        print("1. Search TV shows by genre")
        print("2. Search TV shows by rating")
        print("3. Display all TV shows")
        print("4. Exit")
        print("=" * 50)

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            search_by_genre(input("Press Enter to search TV shows by genre: "))
        elif choice == "2":
            search_by_rating(input("Press Enter to search TV shows by rating: "))
        elif choice == "3":
            display_all_shows()
        elif choice == "4":
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()


