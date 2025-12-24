from tokenize import group


#
# def ai(*args,**kwargs):
#     for i in range(1):
#         print("ваше имя",kwargs["name"])
#         print("ваше  фамилие",kwargs["surname"])
#         print("ваш возрост",kwargs["age"])
#         print("ваш номер кв", args[0])
#         print("ваш город проживание", args[1])
#
# ai(46,"Бишкек",name="Arsen", surname="Kubandykov" , age=32)



#
# def ai(*args,**kwargs):
#     while True:
#
#         print("ваше имя",kwargs["name"])
#         print("ваше  фамилие",kwargs["surname"])
#         print("ваш возрост",kwargs["age"])
#         print("ваш номер кв", args[0])
#         print("ваш город проживание", args[1])
#         break
#
#
# ai(46,"Бишкек",name="Arsen", surname="Kubandykov" , age=32)


#
# def анкета(**kwargs):
#     if kwargs["age"] <= 18:
#         print("вход разрещён",kwargs["age"])
#     else:
#         print("вход запрещён",kwargs["age"])
#
#
# анкета(name="Arsen", surname="Kubandykov" , age=19)



# Задание 1. Приветствие
#
# Цель: научиться использовать *args и **kwargs вместе.
#
# Условие:
# Создай функцию greet(*args, **kwargs), которая:
#
# принимает любое количество имён через *args;
#
# принимает параметр greeting через **kwargs;
#
# выводит приветствие для каждого имени


#
# def greet(*args, **kwargs):
#     greeting = kwargs.get('greeting','hello')
#     for i in args:
#         print(f"{greeting}: {i}")
#
#
# greet("arsen","beka",greeting="hello")








#
# def greet(*args, **kwargs):
#     if "greeting" in kwargs:
#         greeting = kwargs["greeting"]
#     else:
#         greeting = "hello"
#
#     for i in args:
#         print(f"{greeting}, {i}!")
#
# greet("arsen", "beka", greeting='hello')


# Задание 2 Учёт оценок студента 🎓
#
# Цель: использовать args для списка чисел и kwargs для информации.
#
# Условие:
# Создай функцию оценки(*args, **kwargs), которая:
#
# принимает оценки через *args;
#
# принимает имя и группу студента через **kwargs;
#
# выводит средний балл и информацию о студенте.


#
# def оценки(*args, **kwargs):
#     if not args:
#         print("Нет оценок для расчёта среднего балла.")
#         return
#     i = sum(args)/len(args)
#
#     name = kwargs["name"] if "name" in kwargs else "Неизвестный студент"
#     group = kwargs["group"] if "group" in kwargs else "Неизвестная группа"
#
#
#     print(f"Студент: {name}")
#     print(f"Группа: {group}")
#     print(f"Средний балл: {i}")
#
# оценки(4,3,4,5,3,4,3,5, name="Арсен Колхозбеков", group="ТРиУК 1-23")


#
# ##################### git правила  для использование
#
# """
# 1   гитхабе отрктыть новый репозитории
# 2  дать соответсвеющии название репозиторию
# 3 дальше по инструкции для успешного отправление проекта в гитхаб сервер
#
# первый шаг для установки
#
#
# 1 git init
# 2 git add .  git add . точка это загрузить полность проект все что находится
# 2 git add название папки или файла который надо загрузить
# 3 git commit -m "first commit"
# 4 git branch -M main
#  5 git remote add origin https://github.com/ArturUNk2/project_test.git
#   6 git push -u origin main
# """









