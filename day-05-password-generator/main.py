# The Final project of day 05

import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password? "))
nr_symbols = int(input("How many symbols would you like? "))
nr_numbers = int(input("How many numbers would you like? "))


# #Thr Easy level
# password = ""
# for i in range(1 , nr_letters+1) :
#     rand_letters = random.choice(letters)
#     password = random.choice(letters) + password 
    
    
# for i in range(1 , nr_symbols+1) :
#     rand_symbols = random.choice(symbols)
#     password = random.choice(symbols) + password 
   
# for i in range(1 , nr_numbers+1) :
#     rand_numbers = random.choice(numbers)
#     password = random.choice(numbers) + password 
    
        
# print(password)

#Thr Hard level
password_list = []
for i in range(1 , nr_letters+1) :
    rand_letters = random.choice(letters)
    password_list.append(random.choice(letters)) 
    
    
for i in range(1 , nr_symbols+1) :
    rand_symbols = random.choice(symbols)
    password_list.append(random.choice(symbols)) 
   
for i in range(1 , nr_numbers+1) :
    rand_numbers = random.choice(numbers)
    password_list.append(random.choice(numbers))
    
    random.shuffle(password_list)

password = ""
for j in password_list :
    password = password + j 

print(f"Your password is : {password}")

