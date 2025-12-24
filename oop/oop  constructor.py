from symtable import Class

# class Car:
#     #  поля в классе
#     model = "BMW"
#     age = 2024
#     color = "black"
#     country = "Germany"
#     # методы в классе
#     def start(self):
#         return f"{Car.model} стартуй заводи матор "
#     def move(self):
#         return "начать движение"
#     def stop(self):
#         return "стоп на месте и выключи двигатель"
#
#
# Car = Car()
# print(Car.start())

# 1. Класс Book (расширенная версия)
#
# Поля: title, author, year, genre.
# Методы:
#
# details() — вывести все поля
#
# short() — вывести только title + author
#
# year_info() — вывести год


#
# class book:
#     title = "Манас"
#     author = "Сагымбай Орозбаков"
#     year = "1985"
#     genre = "эпос"
#     def details(self):
#         return f"Названия:{self.title} Автор:{self.author} Год:{self.year} Жанр:{self.genre}"
#     def short(self):
#         return f"Название книги: {self.title} Автор книги: {self.author}"
#     def year_info(self):
#         return f"Книга написано в {self.year} году."
#
# book = book()
# print(book.details())
# print(book.short())
# print(book.year_info())



#
# 2  Класс Planet
#
# Поля:name, radius, mass, distance_from_sun, day_length.
# # Методы:
#
# name_info() — название
#
# size() — радиус + масса
#
# orbit() — расстояние от солнца
#
# day() — длина дня
#
# full() — вся информация
#
# class Planet:
#     name = "Земля"
#     radius = "6 371 км"
#     mass = "5,972E24 кг"
#     distance_from_sun =" 149,6 миллионов км"
#     day_length = "12 часов на экваторе"
#     def name_info(self):
#         return f"Названия: {self.name}"
#     def orbit(self):
#         return f"Расстояние от солнца: {self.distance_from_sun}"
#     def day(self):
#         return f"Длина дня: {self.day_length}"
#     def full(self):
#         return f"Вся информация: Названия:{self.name} Радиус:{self.radius} Масса:{self.mass} Расстояние от солнца:{self.distance_from_sun} Длина дня:{self.day_length}"
#
# Planet = Planet()
# print(Planet.name_info())
# print(Planet.orbit())
# print(Planet.day())
# print(Planet.full())
#
#
#
#
#
# 3    Класс Restaurant
#
# Поля: name, cuisine, rating, address, opening_hours.
# Методы:
#
# basic() — название + кухня
#
# rating_info() — рейтинг
#
# location() — адрес
#
# hours() — время работы
#
# all() — всё



# class Restaurant:
#     name = "Винтаж"
#     cuisine = "Итальянская, Стейк-хаус, Европейская, Здоровая, Винный бар, Пивные рестораны"
#     rating = 5,0
#     address = "Бишкек, Аалы Токонбаева 9"
#     opening_hours = "24/7"
#     def basic(self):
#         return f"Название: {self.name}, Кухня: {self.cuisine}"
#     def rating_info(self):
#         return f"Рейтинг: {self.rating}"
#     def location(self):
#         return f"Адрес: {self.address}"
#     def hours(self):
#         return f"Время работы: {self.opening_hours}"
#     def all(self):
#         return f" Название:{self.name} Кухня:{self.cuisine} Рейтинг:{self.rating} Адрес:{self.address} Время работы:{self.opening_hours}"
#
# Restaurant = Restaurant()
# print(Restaurant.basic())
# print(Restaurant.rating_info())
# print(Restaurant.location())
# print(Restaurant.hours())
# print(Restaurant.all())



# 4. Класс Laptop
#
# Поля: brand, model, cpu, ram, storage.
# Методы:
#
# main() — модель + RAM
#
# cpu_info() — процессор
#
# storage_info() — накопитель
#
# full() — все характеристики


#
# class Laptop:
#     brand = "ASUS"
#     model ="ASUS Vivobook S 16 S3607QA_S3607QA"
#     cpu ="Snapdragon(R) X - X126100 - Qualcomm(R) Oryon(TM) CPU, 2956 МГц, ядер: 8, логических процессоров: 8"
#     ram = "16.0 ГБ"
#     storage = "5 ГБ"
#
#     def main(self):
#         return f"Модель:{self.model} RAM:{self.ram}"
#     def cpu_info(self):
#         return f"Процессор:{self.cpu}"
#     def storage_info(self):
#         return f"Накопитель:{self.storage}"
#     def full(self):
#         return f"все характеристики: Бкенд:{self.brand} Модель:{self.model} Процессор:{self.cpu} RAM:{self.ram} Накопитель:{self.storage}"
#
# Laptop = Laptop()
# print(Laptop.main())
# print(Laptop.cpu_info())
# print(Laptop.storage_info())
# print(Laptop.full())




#
# ЗАДАНИЕ: Класс NumberCollector
#
# Условие:
# Создать класс NumberCollector.
#
# Внутри сделать метод collect(), который:
#
# В цикле просит пользователя вводить числа (input()).
#
# Если пользователь вводит "stop" — цикл заканчивается.
#
# Каждый введённый номер добавляется в список внутри объекта.
#
# После завершения цикла метод выводит все собранные числа.
#
# numbers = []
# class NumberCollector:
#     def collect(self):
#         print("Начните ввод чисел. Введите 'stop' для завершения.")
#         while True:
#             a = int(input("Введите число или stop"))
#             if a == "stop":
#                 break
#
#
#         number = int(a)
#         self.numbers.append(number)
#         print(f"Собранные числа: {self.numbers}")
#
#
#
# NumberCollector = NumberCollector()
# NumberCollector.collect()
# print(NumberCollector.collect())




#
# class NumberCollector:
#     def collect(self):
#         numbers = []
#
#         while True:
#             a = input("Введите число или stop для завершения: ")
#
#
#             if a.lower() == "stop":
#                 break
#
#
#             try:
#                 number = int(a)
#                 numbers.append(number)
#             except ValueError:
#                 print("Это не число! Попробуйте снова.")
#
#         print("Собранные числа:", numbers)
# collector = NumberCollector()
# collector.collect()


#
# ЗАДАНИЕ 2: Класс TodoList
#
# Условие:
# Создать класс TodoList.
#
# Внутри сделать метод run(), который:
#
# Создаёт список задач (self.tasks = [])
#
# В цикле предлагает действия:
#
# 1 — добавить задачу
# 2 — показать все задачи
# 3 — выйти
#
#
# Если 1 — запросить текст задачи через input и добавить в список
#
# Если 2 — вывести список всех задач
#
# Если 3 — завершить цикл

#
# class TodoList:
#     def run(self):
#         self.tasks = []
#
#         while True:
#             print("\nВыберите действие:")
#             print("1 — добавить задачу")
#             print("2 — показать все задачи")
#             print("3 — выйти")
#
#             w = input("Введите номер действия: ")
#
#             if w == '1':
#                 a = input("Введите текст задачи: ")
#
#                 self.tasks.append(a)
#                 print(f"Задача '{a}' добавлена.")
#
#             elif w == '2':
#                 print("\nСписок текущих задач:")
#                 if not self.tasks:
#                     print("Список задач пуст.")
#                 else:
#                     print(self.tasks)
#
#             elif w == '3':
#                 print("Выход из программы. До свидания!")
#                 break
#             else:
#                 print("Некорректный ввод. Пожалуйста, введите 1, 2 или 3.")
#
# TodoList = TodoList()
# TodoList.run()







# class Person:
#     def __init__(self,name,age,city):
#         self.name = name
#         self.age = age
#         self.city =city
#
#     def stap(self):
#         return f"10 шагов вперед {self.name}"
#
#
#     def wakeup(self):
#         return f"просыпайся в 7 утра и выежай в город {self.city}"
#
#     def chack(self):
#         return f"сколько тебе лет {self.age}"
#
#
# Person = Person("Arsen","17","Bishkek")
# print(Person.stap())
# print(Person.wakeup())
# print(Person.chack())



# Задание 1. Класс «Учениk»
# Создай класс Student с конструктором, который принимает:
# имя
# возраст
# класс (например, "9A")
# Добавь метод info(), который выводит данные.

#
# class Student():
#     def __init__(self,name,age,Class):
#         self.name = name
#         self.age = age
#         self.Class = Class
#
#     def info(self):
#         return f"Name: {self.name} age: {self.age} Class: {self.Class}"
#
# Student = Student("Arsen",11,5)
# print(Student.info())


#
# Задание 2. Класс «Товар»
#
# Класс Product:
#
# Конструктор принимает:
#
# название товара
#
# цену
#
# количество
#
# Добавь метод:
#
# total_price() — возвращает общую стоимость (цена × количество)

#
# class Product:
#     def __init__(self,name,price,quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#
#     def total_price(self):
#         return f"{self.price * self.quantity}"
#
#
# Product = Product("Nitro",80,2)
# print(Product.total_price())



#
# Задание 3. Класс «Телефонный контакт»
#
# Конструктор принимает:
#
# имя
#
# номер телефона
#
# Метод:
#
# display() — выводит: "Имя: _, Телефон: _"


#
# class Contact:
#     def __init__(self,name,number):
#         self.name = name
#         self.number = number
#     def display(self):
#         return f"name: {self.name} number: {self.number}"
#
# Contact = Contact("Arsen","706246765")
# print(Contact.display())


#
# ЗАДАНИЕ: Класс User c конструктором
# Создать класс User.
# Конструктор (init) должен принимать:
# name — имя пользователя
# age — возраст
# email — почта
# Внутри класса добавить методы:
# info() — выводит имя, возраст и email
# is_adult() — выводит "Совершеннолетний" или "Несовершеннолетний"
# change_email(new_email) — меняет email на новый



# class User:
#     def __init__(self, name, age, email):
#         self.name = name
#         self.age = age
#         self.email = email
#
#     def info(self):
#         return f"name: {self.name} age: {self.age} email: {self.email}"
#
#     def is_adult(self):
#         if self.age >= 18:
#             return "Совершеннолетний"
#         else:
#             return "Несовершеннолетний"
#
#     def change_email(self,new_email):
#         self.email = new_email
#         return f"new email : {self.email}"
#
#
# User = User("arsen",33,"omurbekovich@gmail.com")
# print(User.info())
# print(User.is_adult())
# print(User.change_email("new.arsen@gmail.com"))


# ЗАДАНИЕ 2 — Класс Car
# Создать класс Car.
# Конструктор принимает:
# brand — марка
# model — модель
# year — год машины
# color — цвет
# Добавить методы:
# info() — выводит всю информацию
# repaint(new_color) — меняет цвет
# age() — выводит фразу "Автомобилю X лет" (X = 2025 - year)

#
# class Car:
#     def __init__(self, brand, model, year, color):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.color = color
#     def info(self):
#         return f"brand: {self.brand}, model: {self.model}, year: {self.year}, color: {self.color}"
#
#     def repaint(self,new_color):
#         self.color = new_color
#         return f"new color: {self.color}"
#
#     def age(self):
#         return f"age: {self.year - self.year}"
#
# Car = Car("BMW", "M5", 2000, "red")
# print(Car.info())
# print(Car.repaint("black"))
# print(Car.age())




# ЗАДАНИЕ 3 — Класс Movie
# Создать класс Movie.
# Конструктор принимает:
# title
# year
# rating (оценка от 1 до 10)
# Методы:
# info() — выводит данные
# is_good() — если рейтинг ≥ 7 → "Хороший фильм", иначе "Обычный"
# update_rating(new_rating) — меняет рейтинг



# class Movie:
#     def __init__(self, title, year,rating):
#         self.title = title
#         self.year = year
#         self.rating = rating
#
#     def info(self):
#         return f"title: {self.title} year: {self.year} rating: {self.rating}"
#         # print(f"title: {self.title}")
#         # print(f"year: {self.year}")
#         # print(f"rating: {self.rating}")
#
#
#     def is_good(self):
#         if self.rating >= 7:
#             return f"Хороший фильм {self.rating}"
#         else:
#             return f"Обычный {self.rating}"
#
#
#     def update_rating(self,new_rating):
#         self.rating = new_rating
#         return f"new rating: {self.rating}"
#
# Movie = Movie("Начало",2020,8)
# print(Movie.info())
# print(Movie.is_good())
# print(Movie.update_rating(5))



#
# ЗАДАНИЕ 4 — Класс Rectangle
# Создать класс Rectangle.
# Конструктор принимает:
# width
# height
# Методы:
# area() — выводит площадь
# perimeter() — выводит периметр
# info() — выводит ширину и высоту


# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
#     def info(self):
#         return f"Width: {self.width} Height: {self.height}"
#
# Rectangle = Rectangle(10,20)
# print(Rectangle.area())
# print(Rectangle.perimeter())
# print(Rectangle.info())



























