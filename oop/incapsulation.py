

#   ИНПАКСУЛЯЦИЯ  ООП
# class Car:
#     def __init__(self, model , year, color):
#         self.__model = model
#         self.__year = year
#         self.__color = color
#
#
#     def get(self):
#         return f"маалымат алынды  {self.__model}"
#     def get1(self):
#         return f"2 маалымат алынды  {self.__color}"
#
#
#     def set(self, new_model):
#         self.__model = new_model
#         return f"новая модель обнавлен  {self.__model}"
#
#
# car = Car("BMW",2020,"black")
# print(car.get())
# print(car.get1())
# print(car.set("Mers"))





#
# class Student:
#     def __init__(self, name, grade=None):
#         self.name = name
#         self.__grade = grade
#
#     def get_grade(self):
#         return self.__grade
#
#     def set_grade(self, value):
#         if 1 <= value <= 5:
#             self.__grade = value
#         else:
#             print("Ошибка: Оценка должна быть от 1 до 5.")
#
#
# student1 = Student("arsen")
# student1.set_grade(3)
# print(f"{student1.name} получил оценку: {student1.get_grade()}")
#
# student1.set_grade(6)

#
# Сделай класс User, где есть приватное поле __age.
# Требования:
# сделать геттер и сеттер
# сеттер должен:
# принимать только числа
# если возраст меньше 0 или больше 120 → выводить текст "Некорректный возраст"
#
# class User:
#     def __init__(self, age):
#         self.__age = age
#
#     def get_age(self):
#         return self.__age
#
#     def set_age(self, age):
#         if age < 0 or age > 120:
#             return "Некорректный возраст"
#         else:
#             return self.__age
#
#
# User = User(20)
# print(User.get_age())
# print(User.set_age(20))



# Класс Laptop.

# Приватные поля:
# __brand
# __model
# __ram
# __storage
# Сеттеры:
# ram → можно ставить только 4, 8, 16, 32
# storage → только 128, 256, 512, 1024
# Методы:
# info() → вернуть строку с характеристиками
# upgrade_ram(new_ram)
# если больше текущей — заменить
# иначе — ничего не делать


#
# class Laptop:
#     def __init__(self, brand, model, ram, storage):
#         self.__brand = brand
#         self.__model = model
#         self.__ram = ram
#         self.__storage = storage
#
#     def




# class Animal:
#     def __init__(self, voice, organs, colors, ves,):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#     def Animal_voice(self):
#         return "голос"
#     def move(self):
#         return "начать движение"
#     def slip(self):
#         return "спать"
#
# class Dog(Animal):
#     def __init__(self ,voice, organs, colors, ves, name_dog,poroda, gender):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#         self.name_dog = name_dog
#         self.poroda = poroda
#         self.gender = gender
#
#     def dog_voice(self):
#         return f"{self.voice}"
#     def move_dog(self):
#         return f"start moveing{self.name_dog}"
#     def slip_dog(self):
#         return "спать"
#
#
# dog = Dog("gaf - gaf", "brain", "black",
#           "8кг",
#           " Rex",
#           "Avcharka",
#           "man")
# print(dog.dog_voice())
# print(dog.move_dog())





# наследование используйте тема Пользователи и наследуем мелким классам

#
# class Users:
#     def __init__(self, first_name, last_name, age):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#
#
#     def describe_user(self):
#         return self.last_name
#
#     def greet_user(self):
#         return (self.first_name)
#     def age_user(self):
#         return self.age
#
# class user(Users):
#     def __init__(self, first_name, last_name, age,nick)
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.nick = nick


        # def
            #
            # Условия:
            #
            # Создай
            # базовый
            # класс
            # Transport, где:
            #
            # есть
            # приватные
            # атрибуты
            # speed
            # и
            # capacity(скорость
            # и
            # вместимость),
            #
            # метод
            # move() — выводит
            # "Транспорт движется со скоростью X км/ч",
            #
            # метод
            # get_info() — возвращает
            # скорость
            # и
            # вместимость.
            #
            # Создай
            # классы - наследники:
            #
            # Car — добавь
            # приватный
            # атрибут
            # __fuel,
            # переопредели
            # move() → "Машина едет со скоростью X км/ч. Расход топлива: Y л/100км".
            #
            # Bus — добавь
            # приватный
            # атрибут
            # __route,
            # переопредели
            # move() → "Автобус следует по маршруту Z со скоростью X км/ч".
            #
            # Plane — добавь
            # приватный
            # атрибут
            # __altitude,
            # переопредели
            # move() → "Самолёт летит на высоте H м со скоростью X км/ч".
            #
            # Добавь
            # метод
            # get_info()
            # в
            # каждом
            # классе, чтобы
            # возвращал
            # всю
            # информацию
            # об
            # объекте.
            #
            # 📘 Пример
            # кода(решение):

#
# class Transport:
#     def init(self, speed, capacity):
#         self.__speed = speed
#         self.__capacity = capacity
#
#     def move(self):
#         print(f"Транспорт движется со скоростью {self.__speed} км/ч")
#
#     def get_info(self):
#         return f"Скорость: {self.speed}, Вместимость: {self.capacity} чел."
#
#
# class Car(Transport):
#     def init(self, speed, capacity, fuel):
#         super().init(speed, capacity)
#         self.__fuel = fuel
#
#     def move(self):
#         print(f"Машина едет со скоростью {self._Transportspeed} км/ч. Расход топлива: {self.fuel} л/100км")
#
#     def get_info(self):
#         return f"{super().get_info()}, Расход топлива: {self.__fuel} л/100км"
#
#
# class Bus(Transport):
#     def init(self, speed, capacity, route):
#         super().init(speed, capacity)
#         self.__route = route
#
#     def move(self):
#         print(f"Автобус следует по маршруту {self.route} со скоростью {self._Transportspeed} км/ч")
#
#     def get_info(self):
#         return f"{super().get_info()}, Маршрут: {self.__route}"
#
#
# class Plane(Transport):
#     def init(self, speed, capacity, altitude):
#         super().init(speed, capacity)
#         self.__altitude = altitude
#
#     def move(self):
#         print(f"Самолёт летит на высоте {self.altitude} м со скоростью {self._Transportspeed} км/ч")
#
#     def get_info(self):
#         return f"{super().get_info()}, Высота: {self.__altitude} м"
#
#
#
# transports = [
#     Car(180, 4, 8 ),
#     Bus(90, 50, "№12"),
#     Plane(900, 150, 10000)
# ]
#
# for t in transports:
#     t.move()
#     print(t.get_info())
#     print("-" * 40)



# Домашние задание
# С использованием наследования
# Написать два темы один транспорт 2 люди


#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = None
#         self.set_age(age)
#
#     def get_age(self):
#         return self.__age
#
#     def set_age(self, value):
#         if 6 <= value <= 120:
#             self.__age = value
#         else:
#             raise ValueError("Возраст должен быть от 6 до 120")
#
#
#
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.__grade = None
#         self.set_grade(grade)
#
#     def get_grade(self):
#         return self.__grade
#
#     def set_grade(self, value):
#         if 1 <= value <= 5:
#             self.__grade = value
#         else:
#             raise ValueError("Оценка должна быть от 1 до 5")
#
#     def info(self):
#         print(f"Студент: {self.name}, Возраст: {self.get_age()}, Оценка: {self.get_grade()}")
#
#
#
# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self.subject = subject
#
#     def info(self):
#         print(f"Учитель: {self.name}, Возраст: {self.get_age()}, Предмет: {self.subject}")
#
#
# Student = Student("arsen",18,5)
# Teacher = Teacher("artur", 24, "python")
#
# Student.info()
# Teacher.info()



#
# class Baseclass:
#
#     def sort(self):
#         return "полиморфизм"
# class Main(Baseclass):
#     def sort(self):
#         return "второй полоиморфизм"



# freame = Baseclass()
# freame2 = Main()
# print(freame.sort())
# print(freame2.sort())






# class Pets:
#     def start(self):
#         return "Dog voice"
#
# class Animal:
#     def start(self):
#         return "Cat voice"
#
#
# main1 = Pets()
# main2 = Animal()
# print(main1.start())
# print(main2.start())


#
# class Dog:
#     def cound(self):
#         return "Dog.say() → “Гав!”"
#
# class Cat:
#     def cound(self):
#         return "Cat.say() → “Мяу!”"
#
#
# class Cow:
#     def cound(self):
#         return "Cow.say() → “Муу!”"
#
#
#
# v1 = Dog()
# v2 = Cat()
# v3 = Cow()
# print(v1.cound())
# print(v2.cound())
# print(v3.cound())


#
# Задание
# 1) Создать базовый класс Animal
# Внутри:
# приватные поля: __name, __age
# конструктор
# геттеры / сеттеры
# метод make_sound() — пустой или с обычным текстом
# метод info() — выводит имя и возраст

#
# class Animal:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     def get_name(self):
#         return self.__name
#
#     def get_age(self):
#         return self.__age
#
#     def set_name(self, name):
#         self.__name = name
#
#     def set_age(self, age):
#         self.__age = age
#
#     def make_sound(self):
#         return f"{self.__name} издает звук."
#
#     def info(self):
#         return f"{self.__name} {self.__age}"
#
#
# Animal = Animal("Cat", 3)
# print(Animal.make_sound())
# print(Animal.info())




# yченики должны:
# создать 2 животных (Dog, Cat, Bird)
# поменять возраст у одного (через сеттер!)
# добавить их в зоопарк
# вызвать метод start_show(), который выведет звуки всех животных.

#
# class Animal:
#     def __init__(self, Dog, Cat, Bird):
#         self.Dog = Dog
#         self.Cat = Cat
#         self.Bird = Bird
#
#
#     def start_show(self):
#         return self.Dog, self.Cat, self.Bird
#
# class Cat(Animal):
#     def __init__(self, Dog, Cat, Bird ):
#         self.Dog = Dog
#         self.Cat = Cat
#         self.Bird = Bird
#
#     def start_show(self, Cat):
#         self.Cat = Cat
#         return f"now {self.Cat}"
#
#
# v1 = Dog("ag)
# v2 = Cat("age")
#
# print(v1.start_show("now 2"))
# print(v2.start_show())
# print(v3.cound())


#
# Практическое задание: “Система оплаты PaymentSystem”
# Ученики реализуют разные способы оплаты с общим интерфейсом поведения.
# 🎯 Цель задания
# Научиться:
# скрывать данные класса (инкапсуляция)
# переиспользовать код через наследование
# переопределять методы (полиморфизм)
# 📝 Условия задания
# 1️⃣ Создать базовый класс Payment
# В классе должно быть:
# приватные поля:
# __owner
# __balance
# конструктор
# геттеры для owner и balance
# метод deposit(amount) — пополнение
# метод pay(amount) — общий, может быть переопределён
# метод info()
# 2️⃣ Создать дочерние классы
# 💳 CardPayment
# при оплате взимается комиссия 2%
# переопределить pay()
# 📱 MobilePayment
# комиссия 1%
# если сумма больше 5000 — отказ
# 🪙 CryptoPayment
# без комиссии
# сообщение об анонимности
# 3️⃣ Создать класс PaymentManager
# хранит список оплат
# метод process_all(amount)
# → вызывает pay() у каждого объекта
# 4️⃣ Что должны сделать ученики
# создать 3 способа оплаты
# пополнить баланс
# попытаться оплатить 3000
# вызвать обработку через менеджер




#
# class Payment:
#     def __init__(self, owner, balance):
#         self.__owner = owner
#         self.__balance = balance
#
#
#     def get_owner(self):
#         return self.__owner
#
#     def get_balance(self):
#         return self.__balance
#
#     def deposit(self,amount):
#         if amount < 0:
#             self.__balance += amount
#             return f"Ваш балан пополнен на {amount} Баланс {self.__balance}"
#
#
#     def pay(self,amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             return f"Успешная оплата {amount}"
#         else:
#             return f"Не достаточна средства! ваш баланс: {self.__balance} "
#
#     def info(self):
#         return f"{self.__owner} Баланс {self.__balance}"
#
# # class CardPayment:
# #     def __init__(self, owner, balance, card_number):
# #         self.__owner = owner
# #         self.__balance = balance
# #         self.__card_number = card_number
# class CardPayment(Payment):
#     def pay(self, amount):
#         commission = amount * 0.02
#         total_amount = amount + commission
#         if self.get_balance() >= total_amount:
#
#             super().pay(total_amount)
#             return f"Комиссия 2% ({commission}) включена."
#
#         else:
#             return f"Недостаточно средств (учитывая комиссию {commission})."
#
#
# class MobilePayment(Payment):
#     def pay(self, amount):
#         if amount > 5000:
#             return "Отказ: Сумма мобильного платежа не может превышать 5000."
#
#
#         commission = amount * 0.01
#         total_amount = amount + commission
#         if self.get_balance() >= total_amount:
#             super().pay(total_amount)
#             return f"Комиссия 1% ({commission}) включена."
#         else:
#             return f"Недостаточно средств (учитывая комиссию {commission})."
#
#
#
# class CryptoPayment(Payment):
#     def pay(self, amount):
#         if super().pay(amount):
#             return "Это анонимный платеж."
#
# class PaymentManager:
#     def __init__(self):
#         self.payments = []
#
#     def add_payment_method(self, payment_method):
#         self.payments.append(payment_method)
#
#     def process_all(self, amount):
#         print(f"\n--- Попытка обработки платежа на сумму {amount} через все методы ---")
#         for payment in self.payments:
#             payment.info()
#             payment.pay(amount)
#             payment.info()
#             print("-" * 20)
#
#
#
#
# card.deposit(5000)
# mobile.deposit(3000)
# crypto.deposit(10000)
#

#
# 🟢 Задание №2 — логические операторы
#
# Напиши функцию can_enter(age, has_ticket),
# которая возвращает True, если:
#
# возраст 18 или больше
#
# и есть билет
#
# Иначе False.


# def can_enter(age, has_ticket):
#     if 18 <= age and has_ticket:
#         return True
#     else:
#         return False
#
#
# print(can_enter(18, True))





# Задание №6 — рекурсия + логика
#
# Напиши рекурсивную функцию sum_digits(n):
#
# возвращает сумму цифр числа
#
# нельзя использовать строки


# def sum_digits(n):
#     if n < 10:
#         return n
#     else:
#         return (n % 10) + sum_digits(n // 10)
#
# print(f"Сумма цифр 9: {sum_digits(968)}")



# def sum_digits(n):
#     n = abs(n)
#     if n < 10:
#         return n
#     return n % 10 + sum_digits(n // 10)
#
# print(f"Сумма цифр 12345: {sum_digits(12345)}")














