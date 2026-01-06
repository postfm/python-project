# from sys import stdin

# height_1 = []
# height_2 = []
# for line in stdin:
#     list = line.strip("\n").split()
#     height_1.append(int(list[1]))
#     height_2.append(int(list[2]))
# print(abs(round(sum(height_1) / len(height_1) - sum(height_2) / len(height_2))))

# C - Без комментариев 2.0

# from sys import stdin

# for string in stdin:
#     if string[0] != "#":
#         print(string.split("#")[0].rstrip("\n"))

# D - Найдется все 2.0

# from sys import stdin

# titles = []
# found = []

# for title in stdin:
#     titles.append(title.rstrip("\n"))

# string = titles[len(titles) - 1]
# del titles[-1]

# for title in titles:
#     if title.lower().find(string.lower()) != -1:
#         found.append(title)

# for title in found:
#     print(title)

# E - А роза упала на лапу Азора 6.0

# from sys import stdin

# palindromes = set()

# for input_string in stdin:
#     strings = input_string.rstrip("\n").split()

#     for string in strings:
#         string = "".join(string)
#         palindrome = string[::-1]
#         if palindrome.lower() == string.lower():
#             palindromes.add(string)

# for palindrome in sorted(palindromes):
#     print(palindrome)

# F - Транслитерация 2.0

# TRANSLIT = {
#     "А": "A",
#     "Б": "B",
#     "В": "V",
#     "Г": "G",
#     "Д": "D",
#     "Е": "E",
#     "Ё": "E",
#     "Ж": "ZH",
#     "З": "Z",
#     "И": "I",
#     "Й": "I",
#     "К": "K",
#     "Л": "L",
#     "М": "M",
#     "Н": "N",
#     "О": "O",
#     "П": "P",
#     "Р": "R",
#     "С": "S",
#     "Т": "T",
#     "У": "U",
#     "Ф": "F",
#     "Х": "KH",
#     "Ц": "TC",
#     "Ч": "CH",
#     "Ш": "SH",
#     "Щ": "SHCH",
#     "Ы": "Y",
#     "Э": "E",
#     "Ю": "IU",
#     "Я": "IA",
# }

# file_in = open("cyrillic.txt", "r", encoding="UTF-8")
# for line in file_in:
#     string = line.rstrip("\n")
# string = string.replace("ъ", "")
# string = string.replace("Ъ", "")
# string = string.replace("ь", "")
# string = string.replace("Ь", "")
# string = string.replace("ё", "е")
# string = string.replace("Ё", "Е")
# string = string.replace("й", "и")
# string = string.replace("Й", "И")

# new_string = list(string)


# translit_string = []

# for symbol in new_string:
#     if symbol.upper() in TRANSLIT:
#         if symbol.isupper():
#             translit_string.append(TRANSLIT[symbol].capitalize())
#         else:
#             translit_string.append(TRANSLIT[symbol.upper()].lower())
#     else:
#         translit_string.append(symbol)

# with open("transliteration.txt", "w", encoding="UTF-8") as file_out:
#     file_out.write("".join(translit_string))


# alphabet = {
#     "А": "A",
#     "Б": "B",
#     "В": "V",
#     "Г": "G",
#     "Д": "D",
#     "Е": "E",
#     "Ё": "E",
#     "Ж": "ZH",
#     "З": "Z",
#     "И": "I",
#     "Й": "I",
#     "К": "K",
#     "Л": "L",
#     "М": "M",
#     "Н": "N",
#     "О": "O",
#     "П": "P",
#     "Р": "R",
#     "С": "S",
#     "Т": "T",
#     "У": "U",
#     "Ф": "F",
#     "Х": "KH",
#     "Ц": "TC",
#     "Ч": "CH",
#     "Ш": "SH",
#     "Щ": "SHCH",
#     "Ы": "Y",
#     "Э": "E",
#     "Ю": "IU",
#     "Я": "IA",
#     "Ь": "",
#     "Ъ": "",
# }

# data, encoded_data = "", ""

# with open("cyrillic.txt", encoding="UTF-8") as file_in:
#     for string in file_in:
#         data += string

# for char in data:
#     if char.upper() in alphabet:
#         encoded_data += (
#             alphabet[char.upper()].lower().capitalize()
#             if char == char.upper()
#             else alphabet[char.upper()].lower()
#         )
#     else:
#         encoded_data += char

# with open("transliteration.txt", "w", encoding="UTF-8") as file_out:
#     print(encoded_data, file=file_out)

# G - Файловая статистика

# filename = input()

# with open(filename) as file:
#     numbers = [int(x) for x in file.read().split()]

# print(len(numbers))
# positive_numbers = 0
# for number in numbers:
#     if number > 0:
#         positive_numbers += 1
# print(positive_numbers)
# print(min(numbers))
# print(max(numbers))
# print(sum(numbers))
# print(round(sum(numbers) / len(numbers), 2))

# H - Файловая разница

# first_name = input()
# second_name = input()
# answer_name = input()

# with open(first_name, encoding="UTF-8") as file:
#     set_1 = {x for x in file.read().split()}

# with open(second_name, encoding="UTF-8") as file:
#     set_2 = {x for x in file.read().split()}

# set_3 = set_1 ^ set_2

# sorted_set = sorted(set_3)
# with open(answer_name, "w", encoding="UTF-8") as file_out:
#     for item in sorted_set:
#         print(item, file=file_out)

# I - Файловая чистка

# file_in = input()
# file_out = input()

# with open(file_in, encoding="UTF-8") as file_in:
#     text = file_in.read()

# while text.find("\t") + 1:
#     text = text.replace("\t", "")
# while text.find("  ") + 1:
#     text = text.replace("  ", " ")

# text = "\n".join(string.strip() for string in text.split("\n") if string)

# with open(file_out, "w", encoding="UTF-8") as file_out:
#     file_out.write(text)

# J - Хвост

# some_file = input()

# with open(some_file, "rb") as file_in:
#     file_in.seek(0, 2)
#     file_size = file_in.tell()

#     bytes_to_read = min(4096, file_size)
#     file_in.seek(-bytes_to_read, 2)

#     data = file_in.read(bytes_to_read).decode("UTF-8")
#     lines = data.splitlines()

# for line in lines[-2:]:
#     print(line)

# K - Файловая статистика 2.0

# import json

# file_in = input()
# file_out = input()

# with open(file_in) as file:
#     numbers = [int(x) for x in file.read().split()]

# positive_numbers = 0
# for number in numbers:
#     if number > 0:
#         positive_numbers += 1

# records = {
#     "count": len(numbers),
#     "positive_count": positive_numbers,
#     "min": min(numbers),
#     "max": max(numbers),
#     "sum": sum(numbers),
#     "average": round(sum(numbers) / len(numbers), 2),
# }

# with open(file_out, "w", encoding="UTF-8") as out:
#     json.dump(records, out, ensure_ascii=False, indent=2)

# L - Разделяй и властвуй

# file_numbers = input()
# file_out_even = input()
# file_out_odd = input()
# file_out_eq = input()


# with open(file_numbers, encoding="UTF-8") as file_num:
#     lines = [line.rstrip("\n") for line in file_num]

# file_even = open(file_out_even, "w", encoding="UTF-8")
# file_odd = open(file_out_odd, "w", encoding="UTF-8")
# file_eq = open(file_out_eq, "w", encoding="UTF-8")
# for line in lines:
#     line_even = []
#     line_odd = []
#     line_eq = []
#     numbers = line.split()
#     for number in numbers:
#         digits = list(number)
#         even_digits = 0
#         odd_digits = 0
#         for digit in digits:
#             if int(digit) % 2 == 0:
#                 even_digits += 1
#             else:
#                 odd_digits += 1
#         if even_digits > odd_digits:
#             line_even.append(number)
#         elif even_digits < odd_digits:
#             line_odd.append(number)
#         else:
#             line_eq.append(number)

#     file_even.write(" ".join(line_even) + "\n")
#     file_odd.write(" ".join(line_odd) + "\n")
#     file_eq.write(" ".join(line_eq) + "\n")

# file_even.close()
# file_odd.close()
# file_eq.close()

# M - Обновление данных

# from sys import stdin
# import json

# file_name = input()

# with open(file_name, encoding="UTF-8") as file_in:
#     records = json.load(file_in)

# lines = []
# for line in stdin:
#     lines.append(line.rstrip("\n").split("=="))

# for line in lines:
#     records[line[0].strip()] = line[1].strip()

# with open(file_name, "w", encoding="UTF-8") as file_out:
#     json.dump(records, file_out, ensure_ascii=False, indent=2)

# N - Слияние данных

# import json

# json_name = input()
# json_update = input()

# with open(json_name) as file:
#     source = json.load(file)
# with open(json_update) as file:
#     updates = json.load(file)

# name_key = "name"
# new_dict = {}

# for data in source:
#     name = data.pop(name_key)
#     new_dict[name] = data

# for data in updates:
#     name = data.pop(name_key)
#     if name not in new_dict:  # на случай,если исходный словарь не содержал такого имени
#         new_dict[name] = {}
#     for key in data.keys():
#         if new_dict[name].get(key, "") < data[key]:
#             new_dict[name][key] = data[key]

# with open(json_name, "w") as file:
#     json.dump(new_dict, file, sort_keys=False, indent=4, ensure_ascii=False)

# O - Поставьте себя на моё место

from sys import stdin

answers = list(iter(map(int, stdin.read().strip().splitlines())))

print(*answers)
