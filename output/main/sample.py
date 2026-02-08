# from tkinter import *
# window = Tk()

# password = Entry(width=20)
# password.pack()
# # password = "ijsfowepknfnbpgnkrg"
# def fun() :
#     a = password.get()
#     print(a[-4:])

# button = Button(command=fun)
# button.pack()

# window.mainloop()






# import random
# alphabets = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
# a = random.randint(2, 8)
# print(a)
# list = []
# list = [random.choice (alphabets) for n in range(0, a)]
# list += [random.choice (alphabets) for n in range(0, 4)]
# print(list)




import json

with open("password.json", 'r') as data_file :
    data = json.load(data_file)

if data == "" :
    print("it's empty!")