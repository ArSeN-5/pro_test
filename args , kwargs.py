from tarfile import symlink_exception


#
# def main(*args):
#
#     if args:
#
#         print(args[1])
# main("hello","word",12,34,"sfd")



# def main(*args):
#     for i in args:
#         print(i)
# main(12,2,3,34,"wqet","qwet")

#
# def calculate(*args):
#     total = 0
#     if len(args) > 0 :
#
#         print(f"totalPrice {total}")
#     else:
#
#         print("пусто")
#
# calculate(12, 23,23)

#
# def find_maximum(*args):
#     if not args:
#          print("Нет переданных чисел.")
#
#     max_number = max(args)
#     print(f"Найдено максимальное число: {max_number}")
#
# result = find_maximum(3, 5, 1, 9, 7)
# print(result)
#


# def найти_максимум(*args):
#     if not args:
#         print("Вы не ввели ни одного числа.")
#         return
#
#     максимум = max(args)
#     print(f"Найдено максимальное число: {максимум}")
#
# найти_максимум(2,3,4,2,66)

#
# v = 0
# d = int(input("Введите число"))
# for i in range(2,d,2):
#     v = v + 1
#     if i % 2 == 0:
#         print(i, "четные числа ")
#     else:
#         print("не четные числа")
#

#
# практическое задание с args  уровень сложности  средний
#
# используйте args в функции чтобы показать количество четных чисел
#



# def dd(*args):
#     total = 0
#     for i in args:
#
#         if i % 2 == 0:
#             total += 1
#
#
#     print(f"Количества четных - {total}")
# dd(1,2,3,4,5,6,7,8,9,10)





#
# print("Положительные числа:", h)
# print("Отрицательные числа:", o)
#
# def dd(*args):
#     h = []
#     o = []
#     for i in args:
#        if i > 0:
#            h.append(i)
#        elif i < 0:
#            o.append(i)
#     print(h)
#     print(o)
#
# dd(12,2,3,-9,-8,-3,2,3)



# def dd(*args):
#     h = 0
#     o = 0
#     for i in args:
#        if h > 0:
#            h += 1
#        elif i > 0:
#            o += 1
#     print(f"количества Отрицательных{h}")
#     print(f"количества Положительные {o}")
#
# dd(12,2,3,-9,-8,-3,2,3)








#
#
# def dd(*args):
#     h = []
#     n = []
#     for i in args:
#         if i % 2 == 0:
#             h.append(i)
#         elif i % 1 == 0:
#             n.append(i)
#     print(f"четные числа {h}")
#     print(f"не четные числа {n}")
# dd(1,2,3,4,5,6,7,8)



#
# def calculate(*args):
#     string = ""
#     print("количества слов",len(args))
#     print("")
#     for i in args:
#         far = len(i)
#         print("длина символов")
#         print(f"Строка: '{i}' — длина {far} символов")
#         if len(i) > len(string):
#             string = i
#     print("")
#     print("самая длинная")
#     print(f"'{string}' — самая длинная {len(string)} символов")
# calculate("apple","яблоко","груша","вишня")









# Задание 1. Подсчёт суммы всех чисел
# 🎯 Цель:
#
# Научиться использовать *args для передачи любого количества чисел и их обработки.
#
# 📝 Условие:
#
# Напиши функцию сумма_чисел(*args),
# которая принимает любое количество чисел и выводит их общую сумму.
#
# Если среди аргументов окажется не число — программа должна просто пропустить его
#
#


####1

#
# def сумма_чисел(*args):
#     total = 0
#     for i in args:
#         if isinstance(i, int):
#             total += i
#     print(f"Сумма всех чисел: {total}")
#
# сумма_чисел(2,3,4,5,"args")







#

####8

# def разделить(*args):
#     числа = []
#     строки = []
#     другое = []
#     for x in args:
#
#         if isinstance(x, (int, float)):
#             числа.append(x)
#         elif isinstance(x, str):
#             строки.append(x)
#         else:
#             другое.append(x)
#
#     print("Числа:", числа)
#     print("Строки:", строки)
#     print("Остальное:", другое)
#
# разделить(1, "dom", 3.5, [1,2])

###9
#
# def короткое_слово(*args):
#     слова = [s for s in args if isinstance(s, str)]
#     if not слова:
#         print("Нет слов для анализа.")
#         return
#     короткое = min(слова, key=len)
#     print(f"Самое короткое слово: '{короткое}', длина: {len(короткое)}")
#

# короткое_слово("c++", "java", "python", "a")


###10

# def угадай(*args):
#     if len(args) < 2:
#         print("Загаданное число и попытки!")
#         return
#
#     загаданное = args[0]
#     попытки = args[1:]
#
#     if загаданное in попытки:
#         print(f"Число угадано Попыток было: {len(попытки)}")
#     else:
#         print(f"Не угадал. Загаданное число было: {загаданное}")
#
#
# угадай(2, 2)


#
# Задание 2. Средняя длина слов
# 🎯 Цель:
#
# Закрепить работу с *args и функцией len().
#
# 📝 Условие:
#
# Создай функцию средняя_длина(*args),
# которая принимает любое количество строк и вычисляет среднюю длину всех слов

###2
# #
# def средняя_длина(*args):
#     слова = [s for s in args if isinstance(s, str)]
#     if not слова:
#         print("Нет строк для анализа.")
#         return
#     общая_длина = sum(len(s) for s in слова)
#     средняя = общая_длина / len(слова)
#     print("Средняя длина слов:", round(средняя, 2))
#
# средняя_длина("дом", "машина", "друг")
#
1


# Задание 6. Счётчик повторений
# 🎯 Цель:
#
# Отработать работу с циклами и *args.
#
# 📝 Условие:
#
# Создай функцию повторения(*args),
# которая находит, сколько раз повторяется каждое слово среди всех аргументов.
# Выводить нужно каждое слово и сколько раз оно встречается.


###6
#
# def повторения(*args):
#     ss = {}
#     for arg in args:
#         if isinstance(arg, str):
#             ss += 1
#     print("пов",arg)
#
# повторения(1,2,3,4,5,3)
#




####4
#
# def объединить(*args):
#     строки = [s for s in args if isinstance(s, str)]
#     результат = " ".join(строки)
#     print("Результат:", результат)
#
#
# объединить("hello", "world","!",124)
#

#3 5 7


