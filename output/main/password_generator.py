#PASSWORD Generator

import random

# print ("Welcome to PyPassword Generator!😃😃😃")
def main_password() :
    alphabets = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0' ]

    special_char = [' ', '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~' ]

    # a = int(input("How many Letters would you like in your password? \n"))
    # b = int(input("How many Numbers would you like in your password? \n"))
    # c = int(input("How many Special characters would you like in your password? \n"))
    a = random.randint(8, 10)
    b = random.randint(2, 5)
    c = random.randint(2, 4)
    list = []
    # for i in range (0, a) :
    #     alpha = (random.choice (alphabets))
    #     list.append(alpha)
    list = [random.choice (alphabets) for n in range(0, a)]

    # for i in range (0, b) :
    #     beta = (random.choice (numbers))
    #     list.append(beta)
    list+= [(random.choice (numbers)) for n in range(0, b)]

    # for i in range (0, c) :
    #     gamma = (random.choice (special_char))
    #     list.append(gamma)
    list+= [(random.choice (special_char)) for n in range (0, c)]

    random.shuffle(list)

    string = "".join(list)
    return string
    # for i in list :
    #     string+=i
    # return string
# print(f"Your Password is : {string}")