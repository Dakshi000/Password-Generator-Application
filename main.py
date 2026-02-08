import json
import time
from re import search
from tkinter import *  # * imports everything.
from tkinter import messagebox  # To display popups.
from tkinter import ttk  # To style tkinter widgets.

import pyperclip  # To copy text automatically to clipboard.

import password_generator

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password() :
    password.delete(0, "end")
    key = password_generator.main_password()
    password.insert(END, key)
    pyperclip.copy(key)                         # Used to copy the password automatically to clipboard.

# -------------------------- SEARCH PASSWORD --------------------------------#

def web_search() :
    name = website.get()
    try :
        with open("password.json", 'r') as data_file :
            data = json.load(data_file)
            mail_id = data[name]["email"]
            pass_id = data[name]["password"]
    except FileNotFoundError :
        messagebox.showinfo("File Not Found" ,"Data file doesn't exist.\nPlease try to add passwords to the data file first before searching.")
    except KeyError :
        messagebox.showwarning("Warning", "Website details not found!")
    else :
        messagebox.showinfo("Credentials", f"Here are your credentials for {name} website.\nEmail : {mail_id}\nPassword : {pass_id}")
        pyperclip.copy(pass_id)
    finally :
        website.delete(0, "end")
        password.delete(0, "end")
        website.focus()
# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password() :
    saved = password.get()
    web = website.get()
    mail = email.get()
    new_dict = {web : {'email' : mail, 'password' : saved}}
    if web == "" or saved == "" or mail == "" :
        messagebox.showwarning("Empty Fields", "Please fill all the required fields!")
    if mail[-10:] != "@gmail.com" :
        if mail[-10:] != "@yahoo.com" :
            messagebox.showwarning("Invalid Email","Please enter a valid Email address!")
    else :
        try :
            with open('password.json', 'r') as data_file :         # If we try to read an empty json file, we will get an error.
                data = json.load(data_file)                        # which is : json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
                data.update(new_dict)
        except :
            with open('password.json', 'w') as data_file:
                json.dump(new_dict, data_file, indent=4)
        else :
            with open('password.json', 'w') as data_file:
                json.dump(data, data_file, indent=4)
        finally :    
            website.delete(0, "end")
            password.delete(0, "end")
            messagebox.showinfo("Password Saved", "Successfull")
            website.focus()

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
image1 = PhotoImage(file="logo.png")                    # if we donot type file key the location wouldnt be assigned correctly.
canvas.create_image(100, 100, image=image1)             # Thus the image will not be displayed and it doesnt give error also. Blank white color is displayed.
canvas.grid(column=1, row=0)

label_1 = Label(text="Website:")
label_1.grid(column=0, row=1)

# To style the entry&button widget :
style = ttk.Style()
style.theme_use('vista')
style.map('TButton', lightcolor=[('focus', 'blue')])
style.map('TEntry', lightcolor=[('focus', 'blue')])

website = ttk.Entry(width=32)
website.focus()
website.grid(column=1, row=1)

search_button = ttk.Button(text="Search", width=16, command=web_search)
search_button.grid(column=2, row=1)

label_2 = Label(text="Email/Username:")
label_2.grid(column=0, row=2)

email = ttk.Entry(width=51)
email.grid(column=1, row=2, columnspan=2)
email.insert("end", "mightytarunkumar@gmail.com")

label_3 = Label(text="Password:")
label_3.grid(column=0, row=3)

password = ttk.Entry(width=32)
password.grid(column=1, row=3)

button_1 = ttk.Button(text="Generate Password", command=generate_password)
button_1.grid(column=2, row=3)

button_2 = ttk.Button(text="Add Password", width=51, command=save_password )
button_2.grid(column=1, row=4, columnspan=2)

window.mainloop()




# with open("passwords.txt", 'a') as file :
#             with open("passwords.txt", 'r') as file1 :
#                 a = file1.read()
#             if a == "" :
#                 file.write("website | email | password")
#                 file.write(f"\n{web} | {mail} | {saved}")
#             else :
#                 file.write(f"\n{web} | {mail} | {saved}")
