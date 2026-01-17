import tkinter as tk
from tkinter import ttk


def check_login():
    correct_email = "mrinal.singh@gmail.com"
    correct_password = "Singh1234"
    answer_email = email_entry.get()
    answer_password = password_entry.get()
    if correct_email == answer_email and correct_password == answer_password:
        message_label.configure(text = "Order Successfully Placed")
        email_entry.delete(0,tk.END)
        password_entry.delete(0,tk.END)
    
    else:
        message_label.configure(text = "Incorrect Email or Password")
        email_entry.delete(0,tk.END)
        password_entry.delete(0,tk.END)



window = tk.Tk()
window.geometry("500x500")
window.configure(bg = "white")
window.title("Restaurant order")

email_label = tk.Label(window, text = "Email: ", fg = "black", bg = "white")
email_label.place(x = 70, y = 100)

email_entry = tk.Entry(window, fg = "black", bg = "white", bd = 2, relief = tk.GROOVE)
email_entry.place(x = 200, y = 100)

password_label = tk.Label(window, text = "Password: ", fg = "black", bg = "white")
password_label.place(x = 70, y = 150)

password_entry = tk.Entry(window, fg = "black", bg = "white", bd = 2, relief = tk.GROOVE, show = "*")
password_entry.place(x= 200, y = 150)

food_label = tk.Label(window, text = "Select Food Option:", fg = "black", bg = "white")
food_label.place(x = 70, y = 200)

food_entry = ttk.Combobox(window, values = ["Veg Sandwich", "Chicken Burger", "BLT"])
food_entry.place(x = 200, y = 200)

drink_label = tk.Label(window, text = "Select Drink Option:", fg = "black", bg = "white")
drink_label.place(x = 70, y = 250)

drink_entry = ttk.Combobox(window, values = ["Apple Juice", "Orange Juice", "Coca Cola"])
drink_entry.place(x = 200, y = 250)

submit_button = tk.Button(window, text = "Submit", bg = "white", fg = "black", bd = 3, relief = tk.RAISED, command = check_login)
submit_button.place(x = 200, y = 350)

message_label = tk.Label(window, text = "", fg = "red", bg = "white")
message_label.place(x = 175, y = 400)




window.mainloop()
