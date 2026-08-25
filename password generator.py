import random
characters = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$&?"
password = ""
for i in range(8):
    password += random.choice(characters)
print(password)