# if---если
# not---нет
# and--- и
# or-- или
# else--еще




# задание 1
#
# Попроси ввести возраст.
# Если человек вводит буквы — выводи:
# "Ошибка: нужно вводить только числа!"





# try:
#     a = int(input("Введите возраст"))
#
# except ValueError:
#     print("Ошибка: нужно вводить только числа!")

#
# try:
#     a = int(input("Введите число"))
#     b = int(input("Введите число"))
#     print(a/b)
#
# except ZeroDivisionError:
#     print("неправильного ввода")






# try:
#     a1 = int(input("Введите первое число"))
#     a2 = int(input("Введите второе число"))
#
#     result = input("Введите операцию (+ , - , *  , /): ")
#
#
#     if result=='+':
#         print(a1+a2)
#     elif result=='-':
#         print(a1-a2)
#     elif result=='*':
#         print(a1*a2)
#     elif result=='/':
#         print(a1/a2)
#
# except ValueError:
#     print("Введите число")
# except ZeroDivisionError:
#     print("деление на ноль")





# вам нужно написать функцию, которая принимает age,
# и вы внутри должны проверить integer ли это, если нет то поймать ошибку,
# если try работает без ошибок ты вы должны проверить age на совершеннолетие
# если 18+ доступ разрешен если нет то доступ запрещен,
# и вы поднять ошибку если age отрицательное


# def check_age(age):
#     try:
#         age = int(input("dd"))
#         if age < 0:
#
#         elif age >= 18:
#             print("Доступ разрешён")
#         else:
#             print("Доступ запрещён")
#
# except ValueError:
#     print("Ошибка: возраст должен быть числом!")
# except ValueError:
#     print("Возраст не может быть отрицательным!")
#
# print(check_age("20"))
# print(check_age("abc"))
# print(check_age("-5"))
# print(check_age("15"))


# Задание: 5 Проверка пароля по правилам
#
# Напиши программу, которая:
#
# Пользователь вводит пароль.
#
# Есть функция validate_password(password), которая проверяет:
#
# длина пароля минимум 6 символов
#
# пароль содержит хотя бы одну цифру
#
# пароль содержит хотя бы одну букву
#
# Если пароль не соответствует правилам → вызывается ошибка ValueError с пояснением.
#
# Используй try/except, чтобы ловить ошибки и выводить понятное сообщение.

#
# def validate_password(password):
#     a = input("Введите пароль")
#     if len(password) < 6:
#         print("psd")
#     if password == 'password':
#         return True
#     else:
#         return False





# адание 1 — Фильтр чисел (список + ввод + ошибки)
# 📌 Описание:
#
# Пользователь вводит 10 значений (по одному).
# Твоя задача — сохранить только корректные числа в список.
#
# Если пользователь вводит буквы — программа НЕ ломается.
#
# В конце вывести два списка:
#
# список всех введённых значений
#
# список только чисел





# all_inputs = []
# numbers_only = []
#
# print("Пожалуйста, введите 10 значений:")
#
# for i in range(10):
#     user_input = input(f"Введите значение {i+1}: ")
#     all_inputs.append(user_input)
#     try:
#         num = float(user_input)
#         numbers_only.append(num)
#     except ValueError:
#         pass
#
# print("/nВсе введенные значения:", all_inputs)
# print("Только числа:", numbers_only)



#  Задание 2 — Меню выбора (цикл + условия + функция)
# 📌 Описание:
#
# Сделай меню:
#
# 1 — добавить элемент в список
# 2 — удалить элемент
# 3 — показать список
# 4 — выйти
#
#
# Все операции должны быть внутри цикла while.
# Ошибки от неправильного ввода — обработать в try/except.






# def add_item(my_list):
#     item = input("Введите элемент для добавления: ")
#     my_list.append(item)
#     print(f"'{item}' добавлен в список.")
#
# def remove_item(my_list):
#     item = input("Введите элемент для удаления: ")
#     try:
#         my_list.remove(item)
#         print(f"'{item}' удален из списка.")
#     except ValueError:
#         print(f"'{item}' не найден в списке.")
#
# def show_list(my_list):
#     if not my_list:
#         print("Список пуст.")
#     else:
#         print("Список:")
#         for i, item in enumerate(my_list):
#             print(f"{i+1}. {item}")
#
# def main():
#     my_list = []
#     while True:
#         print("\n     Меню    ")
#         print("1. Добавить элемент")
#         print("2. Удалить элемент")
#         print("3. Показать список")
#         print("4. Выйти")
#
#         try:
#             choice = int(input("Выберите действие (1-4): "))
#
#             if choice == 1:
#                 add_item(my_list)
#             elif choice == 2:
#                 remove_item(my_list)
#             elif choice == 3:
#                 show_list(my_list)
#             elif choice == 4:
#                 print("Выход из программы.")
#                 break
#             else:
#                 print("Неверный ввод. Пожалуйста, введите число от 1 до 4.")
#         except ValueError:
#             print("Ошибка ввода. Пожалуйста, введите число.")
#
# if __name__ == "__main__":
#     main()



#
# 🔹 Задача 1— Сумма чисел до ошибки
# Описание:
#
# Пользователь вводит числа в цикле.
# Суммируй все числа, пока пользователь не введёт stop.
# Если ввёл что-то не число — выводи сообщение и пропускай.



#
# total = 0
# while True:
#         word = input("введите число или stop")
#         if word == "stop":
#             break
#         try:
#             a = int(word)
#             total += a
#         except ValueError:
#             print("Ошибка: вы ввели не число, оно будет пропущено.")
#
# print(f"Итоговая сумма: {total}")



# задание 2
#
#
# сортировка чисел в списке прежде чем добавить в список пользователь должен ввести эти числа если не число а буквы тогда пропускаем
#
# все числа который ввел пользователь должны быть  в списке и быть от сортированы


#
# def ss():
#     numbers = []
#     a = int(input("Введите число"))
#     try:
#         for i in range(1,a,1):
#             b = input(f"Введите число {i + 1}")
#             numbers.sort(b)
#
#
#     except ValueError:
#         print("Пропустить")
#     numbers.sort()
#     print(numbers)
#
# ss()









#
# list = []
# while True:
#     a = input("Введите число или 'stop' для завершения: ")
#     if a == 'stop':
#         break
#     try:
#         list.append(int(a))
#     except ValueError:
#         print("Не является числом и будет пропущено.")
# list.sort()
# print("Отсортированный список чисел:", list)


# Задача 3— Проверка словаря
# Описание:
#
# Есть словарь с людьми и их возрастом.
# Пользователь вводит имя, чтобы узнать возраст.
#
# если имени нет → ошибка
#
# если возраст не число → ошибка

#
# dict = {'aa':12, 'bb':14, 'ss':"hdsf"}

# while True:
#     try:
#         name = input("Введите имя: ")
#
#         if name not in data:
#             raise ValueError("Такого имени нет в словаре!")
#
#         age = data[name]
#
#         if not isinstance(age, int):
#             raise TypeError("Возраст должен быть числом!")
#
#         print(f"{name} - {age} лет")
#
#     except ValueError as ve:
#         print("Ошибка:", ve)
#
#     except TypeError as te:
#         print("Ошибка:", te)
#
# check(dict)


























