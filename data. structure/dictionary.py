##    dictionary  словарь
from ctypes import HRESULT
from datetime import time
from idlelib.pyshell import extended_linecache_checkcache

# dict = {"name": "nurbek", "surname": "Ulanov"}
# print(dict["name"] )
# #
# dict = {"name": "nurbek","surname":"ulanov","adrees":"kokjar"}
# for i in range(1,4):
#      a = input("Введите имя")
#      if dict["name"] in a:
#          print("Ты угадал")
#          break
#      else:
#          print("не угадал")



# dict = {"nomer": "345678","nomer1":"12345678","nomer2":"345656"}
# while True:
#     print("Добро пожаловать ")
#     print("1 показать контакты")
#     print("2 довавить нового пользователя")
#     print("3 удалить")
#     print("4 выход")
#     w = input("Выберите действие (1-4)")
#     if w == "1":
#         print()
#         print(dict)
#         print()
#
#     elif w == "2":
#         a = input("введите имя")
#         p = input("Введите номер")
#         dict[a] = p
#         print()
#         print("успешно добабавлена")
#         print()

#     elif w == "3":
#         s = input("удалить пользователя")
#         del dict[s]
#         print()
#         print("Успешно удален")
#         print(dict)
#         print()
#
#     elif w == "4":
#         print()
#         print("выход")
#         break







# dict = {"apple":"яблоко", "pear":"груша"}
#
# while True:
#     print("1 Переводчик англ на русский")
#     print("2 выйти")
#     w = input("выберите действие (1-2)")
#
#     if w == "1":
#         g = input("Введите слово")
#         print(dict[g])
#         print("успешно переведён")
#     else:
#         print("нет")
#         a = input("введите слово")
#         p = input("Введите перевод")
#         dict[a] = p
#         print()
#         print("успешно добабавлена")
#         print()
#     elif w == "2":
#         print("Выход")
#         break




# dict = {"apple":"яблоко", "pear":"груша"}

# while True:
#     print("1 Переводчик англ на русский")
#     print("2 выйти")
#     w = input("выберите действие (1-2)")
#
#     if w == "1":
#         g = input("Введите слово")
#         print(dict[g])
#         print("успешно переведён")
#     else:
#         a = input("введите слово")
#         p = input("Введите перевод")
#         dict[a] = p
#         print()
#         print("успешно добабавлена")
#         print()
#         print("нет")
#         a = input("введите слово")
#         p = input("Введите перевод")
#         dict[a] = p
#         print()
#         print("успешно добабавлена")
#         print()
#         if w == "2":
#             print("Выход")
#             break





# dictionary = {"привет":"hi","пока":"bai"}


# while True:
#     print("dобро пожаловать на переводчик")
#     print(" 1 от руского на английсский")
#     print(" 3 выйти из переводчика ")
#     b = input("выберите услугу")
#     print()
#     if b == "1":
#         a = input("введите слово которое хотите первести ")
#         print("успешно преведено")
#         print(dictionary.get(a))
#     elif b == "3":
#         print("выход из переводчика")
#         break
#     else:
#         print()
#         print("такого слова в переводе нет но вы можете добавить его сами в ручную")
#         m = input("ведите его перевод")
#         dictionary[a] = m
#
# print("спасибо что воспользовались нашим переводчиком ")
# print("до свидание")









# dict = {"пон":"12",
#         "вт":"15",
#         "ср":"13",
#         "чт":"44",
#         "пт":"55"}
# while True:
#     print("1 Показать всю погоду")
#     print("2 добавить день и тем")
#     print("3 изменить")
#     print("4 найти самый жаркий день")
#     print("5 выход из программы")
#     w = input("выберите действие (1-5)")
#
#     if w == "1":
#         print(dict)
#
#     elif w == "2":
#         a = input("введите день")
#         p = input("Введите градус")
#         dict[a] = p
#         print()
#         print("успешно добабавлена")
#         print()
#
#     elif w == "3":
#         q = input("выберите день которого хотите изменить")
#         x = input("Введите градус")
#         dict[q] = x
#         print("успешно изменен")
#
#
#     elif w == "4":
#         print("пт",dict["пт"])
#
#
#     elif w == "5":
#         print("программа закрыта")
#         break
#     else:
#         print()
#         print('ошибка выберите число от 1 до 5')
#         print()



# list = [1,3,4,5,6]
# list = list[::-1]
# print(list)




#
# g = []
# b = []
# s = []
# produck = {
#     "лук": "24 сомов",
#     "чипсы ":"45 сомов",
#     "кока кола":"150 сомов",
#     "дирол":"6 сомов",
#     "c":"25 сомов",
#     "игрушка робот":"250 сомов",
#     "v":"100сомов",}
#
# while True:
#     print("добро пожаловать!!!")
#     print(" 1 проверить что у нас есть в магазине")
#     print(" 2 начать выбирать ")
#     print(" 3 посмотреть корзину")
#     print(" 4 выход из магазина")
#     a = input("выберите услугу")
#     print()
#     if a == "1":
#         print(produck)
#         print()
#     elif a == "2":
#         b = input("выберите продукт")
#         g = input("выберите продукт")
#         print(b)
#         print(g)
#         print("успешно выбрано")
#     elif a == "3":
#
#         print(produck[b] + produck[g])
#
#     elif a == "4":
#         print("спасибо за покупку до свидание")
#         break


#
# dict = {
# "ит":"ит",
# "пил":"пил"
#
# }
# h = 0
# while True:
#     a = input('Введите слово')
#     p = input("Введите градус")
#     if dict[a] = p
#        h = h + 1
#


# print("выход из программы",h)










#
#
# задание на дом (homework)
# подсчет слов   цель написать программу которая будет
# ввести себя условия работы с словарем пользваотель введет слова и будет добавляться
# в словварь и использывать безконечный цикл для добавление в словарь слова
# если пользваоетль введет слово стоп тогда программа остановиться и выход
# главная цель в результате после выхода посчетать количество слов сколько слов
# было добавлено вслварь
# пример
# показать этот результат только после выхода из программы
# результат
# кот: было написано 3 раза
# сабака было написано 1 раз
#






# dict = {}
# s = 0
# while True:
#     a = input("Введите слово")
#     if a == "стоп":
#         break
#     if a in dict:
#         dict[a] += 1
#     else:
#         dict[a] = 1
#
# print("рез")
# for w in dict:
#     print()

# words = {}
#
# while True:
#     word = input("введите слово")
#     if word == "stop":
#         print("выход")
#         break
#
#     elif word in words:
#         words[word] += 1
#     else:
#         words[word] = 1
# print("рузультат")
# for w in words:
#     print(f"ваше слово -- {w}", f"ваше количество слов -- {words[w]}",)












