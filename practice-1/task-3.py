import secrets
import string

password = []
for _ in range(3):
    password.append(secrets.choice(string.ascii_uppercase))
    password.append(secrets.choice(string.digits))
for _ in range(2):
    password.append(secrets.choice('!@#$%^&*'))
secrets.SystemRandom().shuffle(password)
print(''.join(password))
