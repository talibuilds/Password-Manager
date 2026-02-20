from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_list = []

    rand_letters = [choice(letters) for i in range(randint(8, 10))]
    rand_numbers = [choice(numbers) for i in range(randint(2, 4))]
    rand_symbols = [choice(symbols) for i in range(randint(2, 4))]

    password_list = rand_letters + rand_numbers + rand_symbols
    shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password) #copy to clipboard


    password_input.insert(0, password)
    messagebox.showinfo(title="Alert", message="Your password has been successfully copied")


# SAVE PASSWORD
def save():
    with open("data.txt", "a") as file:
        username = username_input.get()
        website = website_input.get()
        password = password_input.get()

        if(username=="" or password==""):
            messagebox.showerror(title="Error", message="Username or Password cannot be blank")
        else:
            is_save = messagebox.askyesno(title=website, message= f"Username: {username}\nPassword: {password}\nDo you want to save it?")
            if is_save:
                file.write(f"{website} | {username} | {password}\n")
                website_input.delete(0, END)
                password_input.delete(0, END)
                messagebox.showinfo(title=website, message="Password has been saved successfully")


# UI SETUP 

window = Tk()
window.title("Password Manager - By TALIB")
window.config(padx=20, pady=20)
window.resizable(False, False)

canvas =Canvas(width=200, height=200)
img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=img)
canvas.grid(row=0, column=1)

website_lable = Label(text="Website: ")
website_lable.grid(row=1, column=0)
website_input = Entry(width=52)
website_input.grid(row=1, column=1, columnspan=2, sticky="w", pady=5)

username_lable = Label(text="Username/Email: ")
username_lable.grid(row=2, column=0)
username_input = Entry(width=52)
username_input.insert(0, "talib123@gmail.com")
username_input.grid(row=2, column=1, columnspan=2, sticky="w", pady=5)

password_lable = Label(text="Password: ")
password_lable.grid(row=3, column=0)
password_input = Entry(width=21)
password_input.grid(row=3, column=1, sticky="w")

generate_btn = Button(text="Generate Passowrd", width=14, bg="white", command=generate)
generate_btn.grid(row=3, column=2)

add_btn = Button(text="Add", width=36, command=save)
add_btn.grid(row=4, column=1, columnspan=2, pady=10)









mainloop()