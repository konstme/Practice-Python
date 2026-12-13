n = int(input())
length = 1
count = 9
start = 1

# Пропускаем целые группы чисел одной длины.
while n > length * count:
    n -= length * count
    length += 1
    count *= 10
    start *= 10

start += (n - 1) // length
s = str(start)

print(int(s[(n - 1) % length]))
