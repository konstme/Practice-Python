from collections import Counter

user_input = input('Введите строку: ').lower()
counter = Counter(user_input)
print('Количество каждого символа:', dict(counter))
most_common = counter.most_common(3)
print('Три самых частых символа:')
for char, count in most_common:
    print(f'{char}: {count}')
