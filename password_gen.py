import random

print("Welcome to the Password Generator!")

letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
symbols = '!#$%&()*+'

nr_letters = int(input("How long do you want you password to be? "))

password_list = []
for char in range(nr_letters):
    password_list.append(random.choice(letters + numbers + symbols))
random.shuffle(password_list)
password = ''.join(password_list)
print(f"Your password is: {password}")
