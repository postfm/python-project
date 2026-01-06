# numbers=[]
# for i in range(5):
#   numbers.append(int(input()))
# print(numbers)

# numbers=[int(input()) for i in range(5)]
# print(numbers)

# numbers = [int(input()) for i in range(5)]
# avg = sum(numbers) // len(numbers)
# numbers = [element for element in numbers if element > avg]
# print(numbers)

# numbers = (int(input()) for i in range(5))
# print(numbers)

# matrix = [[int(x) for x in input().split()] for i in range(5)]
# print(matrix)

# zeros = [[0] * 5 for i in range(5)]
# print(zeros)

# zeros[0][0] = 1
# print(zeros)

# text = "Строка символов"
# codes = [ord(symbol) for symbol in text]
# print(codes)

# countries = {
#     "Россия": ["русский"],
#     "Беларусь": ["русский", "белорусский"],
#     "Бельгия": ["немецкий", "французский", "нидерландский"],
#     "Вьетнам": ["вьетнамский"],
# }

# multiple_lang = [
# country for (country, lang) in countries.items() if len(lang) > 1]

# print(multiple_lang)

# countries = {
#     country: capital
#     for country, capital in [
#         ("Россия", "Москва"),
#         ("Беларусь", "Минск"),
#         ("Сербия", "Белград"),
#     ]
# }

# print(countries)

# numbers = (int(input()) for i in range(5))

# for number in numbers:
#     print(number)

# import sys

# numbers_iter = (i for i in range(10**6))
# print(f"Итератор занимает {sys.getsizeof(numbers_iter)} байт.")
# numbers_iter = list(range(10**6))
# print(f"Список занимает {sys.getsizeof(numbers_iter)} байт.")

# from timeit import timeit

# print(round(timeit("s = '; '.join(str(x) for x in range(10**7))", number=10), 3))

# print(
#     round(timeit("s = '; '.join([str(x) for x in list(range(10**7))])", number=10), 3)
# )

# x = 5
# print(id(x))
# x = 10
# print(id(x))

# x = 1
# y = x
# print(id(x))
# print(id(y))
# print(x is y)

# x = [el**2 for el in range(5)]
# y = [el**2 for el in range(5)]
# print(x == y)
# print(x is y)

# x = 5
# print(f"{x}, id={id(x)}")
# x = 10
# print(f"{x}, id={id(x)}")

# numbers = [1, 2, 3]
# print(f"{numbers}, id = {id(numbers)}")
# numbers = numbers + [4]
# print(f"{numbers}, id = {id(numbers)}")

# x = [1, 2, 3]
# y = x
# x[0] = 0
# print(x)
# print(y)

# x = [1, 2, 3]
# y = x[:]
# x[0] = 0
# print(x)
# print(y)

# from copy import deepcopy

# numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# numbers_copy = numbers[:]
# print([numbers_copy[i] is numbers[i] for i in range(len(numbers))])

# # numbers_copy = [elem[:] for elem in numbers]

# numbers_copy = deepcopy(numbers)
# print([numbers_copy[i] is numbers[i] for i in range(len(numbers))])


# a = 5
# b = -4

# print(b + 1 if a < b else b - 1)
# power = [el**2 for el in range(a, b + 1 if a < b else b - 1, 1 if a < b else -1)]
# print(power)

numbers = {15, 49, 36}
numbers = {
    number: [divider for divider in range(1, number + 1) if number % divider == 0]
    for number in numbers
}
print(numbers)
