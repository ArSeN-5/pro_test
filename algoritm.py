################           Алгоритм сортировка вставкой


# def bsort(a):
#     lenght = len(a)
#     for i in range(lenght):
#         for j in range(0, lenght - i - 1):
#             if a[j] > a[j + 1]:
#                 temp = a[j]
#                 a[j] = a[j + 1]
#                 a[j+1] = temp
#     print(a)
#
# a = [3,6,8,2,4,1,89,43]
# bsort(a)
#
#
#


# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         current_element = arr[i]
#         j = i - 1
#         while j >= 0 and current_element < arr[j]:
#             arr[j + 1] = arr[j]
#             j -= 1
#         arr[j + 1] = current_element
#     return arr
# my_list = [12, 11, 13, 5, 6]
# sorted_list = insertion_sort(my_list)
# print([12, 11, 13, 5, 6])
# print("Отсортированный список:", sorted_list)










#
# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         key = arr[i]
#         j = i - 1
#         while j >= 0 and key < arr[j]:
#             arr[j + 1] = arr[j]
#             j -= 1
#
#         arr[j + 1] = key
#         return arr
#
# my_list = [12, 11, 13, 5, 6]
# sorted_list = insertion_sort(my_list)
# print("Отсортированный список:", sorted_list)

# Задание 2. «Сортировка с пропусками»
#
# Дан список чисел.
# Но часть элементов нужно пропускать — сортировать только нечётные индексы.
#
#
# def sort_odd_indexes(lst):
#     odd_elements = [lst[i] for i in range(len(lst)) if i % 2 == 1]
#     odd_elements.sort()
#     j = 0
#     for i in range(len(lst)):
#         if i % 2 == 1:
#             lst[i] = odd_elements[j]
#             j += 1
#
#     return lst
#
# nums = [10, 5, 7, 2, 8, 3]
# print(sort_odd_indexes(nums))
#
# nums = [10, 5, 20, 3, 7]
# def find_number(lst):
#     a = int(input("Введите число"))
#     nums = int(a)
#     if nums in lst:
#
#         print("Ввод должен быть числом!")
#
#
#
#
#     if nums in lst:
#         print("Есть в списке")
#     else:
#         print("Нет в списке")
#
#
# find_number(nums)

























