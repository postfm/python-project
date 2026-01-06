# from itertools import product

# print(list(product("ABC", repeat=2)))

# from itertools import count

# for value in count(0, 0.001):
#     if value > 1:
#         break
#     print(round(value, 3))

# from itertools import cycle

# s = ""
# for letter in cycle("ABC"):
#     if len(s) == 10:
#         break
#     s += letter

# print(s)

# from itertools import repeat

# print(list(repeat("ABC", 5)))

# from itertools import accumulate

# for value in accumulate([1, 2, 3, 4, 5]):
#     print(value)

# from itertools import chain

# values = list(chain("ABC", "ULR", ":PB"))
# print(values)

# from itertools import chain

# values = list(chain.from_iterable(["ABC", "ULR", ":PB"]))
# print(values)

# from itertools import product

# values = list(product([1, 2, 3], "АБВГ"))
# print(values)

# from itertools import product

# values = list(product([1, 2, 3], "АБВГ", repeat=2))
# print(values)

# from itertools import permutations

# values = list(permutations("АБВ"))
# print(values)

# from itertools import combinations

# values = list(combinations("АБВ", 2))
# print(values)

# from itertools import combinations_with_replacement

# values = list(combinations_with_replacement("АБВ", 2))
# print(values)

# for index, value in enumerate("ABC", 1):
#     print(index, value)

# print(list(zip("ABCDEF", [1, 2, 3, 4, 5], strict=True)))

# data = list(input().split())
# for index, element in enumerate(data, 1):
#     print(f"{index}. {element}")

# data_1 = list(input().split(", "))
# data_2 = list(input().split(", "))
# data = list(zip(data_1, data_2))
# for name_1, name_2 in data:
#     print(f"{name_1} - {name_2}")

# from itertools import count

# start, end, step = map(float, input().split())
# for value in count(start, step):
#     if value > end:
#         break
#     print(f"{value:.2f}")

# from itertools import accumulate

# data = map(lambda word: word + " ", input().split())
# for value in accumulate(data):
#     print(value)

# from itertools import chain

# data_1 = input().split(", ")
# data_2 = input().split(", ")
# data_3 = input().split(", ")
# data = sorted(list(chain(data_1, data_2, data_3)))
# for index, element in enumerate(data, 1):
#     print(f"{index}. {element}")

# from itertools import product

# suits = ["пик", "треф", "бубен", "червей"]
# weights = [
#     "2",
#     "3",
#     "4",
#     "5",
#     "6",
#     "7",
#     "8",
#     "9",
#     "10",
#     "валет",
#     "дама",
#     "король",
#     "туз",
# ]
# suit = input()
# suits.remove(suit)
# values = list(product(weights, suits))
# for weight, suit in values:
#     print(weight, suit)

# from itertools import combinations

# N = int(input())
# data = []
# for _ in range(N):
#     data.append(input())
# values = list(combinations(data, 2))
# for gamer_1, gamer_2 in values:
#     print(f"{gamer_1} - {gamer_2}")

# from itertools import cycle

# M = int(input())
# menu = []
# for _ in range(M):
#     menu.append(input())
# N = int(input())
# menus = []
# for item in cycle(menu):
#     menus.append(item)
#     print(item)
#     if len(menus) == N:
#         break

# from itertools import product

# N = int(input())
# numbers = [i for i in range(1, N + 1)]
# numbers = list(product(numbers, numbers, repeat=1))
# mult = []
# for number_1, number_2 in numbers:
#     mult.append(number_1 * number_2)

# for i in range(N):
#     print(*mult[(i * N): (i * N + N)])

# from itertools import product

# N = int(input())
# numbers = [i for i in range(1, N + 1)]
# numbers = list(product(numbers, numbers))
# print("А Б В")
# for a, b in numbers:
#     if a + b < N:
#         print(a, b, N - (a + b))

# N = int(input())
# M = int(input())
# column_size = int(len(str(M * N)))
# linear = [i for i in range(1, N * M + 1)]
# iters = [iter(linear)] * M
# result = list(zip(*iters))
# for row in result:
#     for el in row:
#         print(f"{el:{column_size}}", end=" ")
#     print()


# N = int(input())
# data = []
# for _ in range(N):
#     result = input().split(", ")
#     for el in result:
#         data.append(el)
# for index, element in enumerate(sorted(data), 1):
#     print(f"{index}. {element}")

# from itertools import permutations

# N = int(input())
# names = []
# for _ in range(N):
#     names.append(input())
# values = list(permutations(sorted(names)))
# for value in values:
#     print(", ".join(value))

# from itertools import permutations

# N = int(input())
# names = []
# for _ in range(N):
#     names.append(input())
# values = list(permutations(sorted(names), r=3))
# for value in values:
#     print(", ".join(value))


# from itertools import permutations

# N = int(input())
# food = []
# for _ in range(N):
#     result = input().split(", ")
#     for el in result:
#         food.append(el)
# values = list(permutations(sorted(food), r=3))
# for value in values:
#     print(*list(value))

# from itertools import chain, permutations, product

# suit = input().strip()
# rank = input().strip()

# suits = {"буби": "бубен", "пики": "пик", "трефы": "треф", "черви": "червей"}
# ranks = ["10", "2", "3", "4", "5", "6", "7", "8", "9", "валет", "дама", "король", "туз"]

# ranks.remove(rank)

# deck = product(ranks, suits.values())

# triplets = permutations(deck, 3)

# triplets = [
#     triplet for triplet in triplets if suits[suit] in chain.from_iterable(triplet)
# ]
# # triplets.sort()

# sorted_combinations = sorted(triplets)
# for combination in sorted_combinations[:10]:
#     print(", ".join(f"{rank} {suit}" for rank, suit in combination))

from itertools import chain, combinations, product

suit = input().strip()
rank = input().strip()
hand = input()

suits = {"буби": "бубен", "пики": "пик", "трефы": "треф", "черви": "червей"}
ranks = ["10", "2", "3", "4", "5", "6", "7", "8", "9", "валет", "дама", "король", "туз"]

ranks.remove(rank)

deck = product(ranks, suits.values())

triplets = combinations(deck, 3)
triplets = [
    triplet for triplet in triplets if suits[suit] in chain.from_iterable(triplet)
]
triplets.sort()

print_next = False

for triplet in triplets:
    if print_next:
        print(", ".join(f"{rank} {suit}" for rank, suit in triplet))
        break
    if ", ".join(f"{rank} {suit}" for rank, suit in triplet) == hand:
        print_next = True
