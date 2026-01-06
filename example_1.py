count = int(input())

result = 0

for _ in range(count):
    s = ''
    while (string := input()) != 'ВСЁ':
        s += string
        s += ' '
        print(s)
    if 'зайка' in s:
        result += 1
print(result)