

#
# def main(a):
#     if a == 1:
#         return 1
#     return a * main(a-1)
# print(main(5))

#
# def main(a):
#     if a == 1:
#         return 1
#     return a + main(a-1)
#
# print(main(5))
#
# первая задача
#
# 1. Обратный отсчёт
# Напиши функцию countdown(n), которая выводит числа от n до 1, а затем строку "Старт!".

#
# def countdown(n):
#     if n <= 0:
#         return
#     else:
#         print(n)
#         countdown(n - 1)
# print("Старт")
# countdown(5)


#
# def countdown(n):
#     if n == 0:
#         return
#     else:
#         print(n)
#         countdown(n - 1)
#
# countdown(5)
# print("Старт")


#
# Задание 2
#
# Сумма элементов списка
#
# Описание:
# Создай функцию sum_list(lst), которая с помощью рекурсии возвращает сумму всех чисел в списке.



# def sum_list(lst):
#
#     if not lst:
#         return 0
#     return lst[0] + sum_list(lst[1:])
#
# numbers = [3, 5, 2, 8, 1]
# print("Сумма ", sum_list(numbers))





# def power(a, b):
#     if b == 0:
#         return 1
#
#     elif b < 0:
#         return 1 / power(a, -b)
#
#     else:
#         return a * power(a, b - 1)
# print(power(2,3))

#
# def pal(s):
#     return s[::-1] == s
#
# while True:
#     s = input("Введите полиндром")
#     s == "stop"
#     if pal(s):
#         print(f"{s} Это полиндром ")
#     else:
#         print(f"{s} не полиндром")




#
# def gcd(a, b):
#     if b == 0:
#         return a
#     else:
#         return gcd(b, a % b)
#
# print(gcd(108, 360))






#
# def is_sorted(lst):
#     if len(lst) <= 1:
#         return True
#     if lst[0] > lst[1]:
#         return False
#
#     return is_sorted(lst[1:])
#
#
# print(is_sorted([1, 2, 3, 4, 5])")
# print(is_sorted([1, 3, 2, 4, 5]))
# print(is_sorted([]))
# print(is_sorted([7]))
# print(is_sorted([5, 4, 3]))


#
# def is_sorted(lst):
#     if len(lst) <= 1:
#         return True
#     if lst[0] > lst[1]:
#         return False
#     return is_sorted(lst[1:])
#
# list = [
#     [1, 2, 3, 4, 5],
#     [1, 3, 2, 4, 5],
#     [],
#     [7],
#     [5, 4, 3]
# ]
#
# for l in list:
#     print(f"{l}  {is_sorted(l)}")








#
# def is_list_sorted(array: list) -> bool:
#     for i, v in enumerate(array):
#         try:
#             if v < array[i + 1] or v == array[i + 1]:
#                 continue
#             else:
#                 return False
#         except IndexError:
#             return True
#
#
# print(is_list_sorted([1, 2, 3]))
# print(is_list_sorted([1, 1, 2, 4, 5, 1]))
# print(is_list_sorted([1, 1, 1]))
# print(is_list_sorted([1, 3, 2]))
# print(is_list_sorted([3, 1, 2]))

#
# def reverse_number(n, reversed_n=0):
#     if n == 0:
#         return reversed_n
#     else:
#         last_digit = n % 10
#         new_reversed_n = reversed_n * 10 + last_digit
#         new_n = n // 10
#         return reverse_number(new_n, new_reversed_n)
#
# number = 12345
# reversed_num = reverse_number(number)
# print(f"Исходное число: {number}")
# print(f"Перевернутое число: {reversed_num}")


#
# def count_digits(n):
#   if n < 10:
#     return 1
#   else:
#     return 1 + count_digits(n // 10)
#
#
# number = 12345
# print(f"Количество цифр в числе {number}: {count_digits(number)}")
#





















