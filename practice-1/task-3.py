#Создайте генератор паролей из 8 символов,
#содержащий:
#• 3 случайные буквы (верхний регистр);
#• 3 случайные цифры;
#• 2 специальных символа (!@#$%^&*).

import secrets
import string

password = []
for _ in range(3):
    password.append(secrets.choice(string.ascii_uppercase))
    password.append(secrets.choice(string.digits))
for _ in range(2):
    password.append(secrets.choice("!@#$%^&*"))
secrets.SystemRandom().shuffle(password)
print(''.join(password))
