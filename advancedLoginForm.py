import tkinter as tk
from tkinter import messagebox

username = None
password = None
logged_in = False

window = tk.Tk()
window.configure(bg="#2619bd")
frame = tk.Frame(window)
window.title("Login")


#define widget

#labels
title_lab = tk.Label(frame, text="Login Page", font=("Times New Roman", 30), fg="#741491")
user_lab = tk.Label(frame, text="Username", font=("Times New Roman", 20), fg="#741491")
password_lab = tk.Label(frame, text="Password", font=("Times New Roman", 20), fg="#741491")


#entry
user_ent = tk.Entry(frame, font=("Times New Roman", 20), fg="#741491")
password_ent = tk.Entry(frame, font=("Times New Roman", 20), fg="#741491")

#button
signin_but = tk.Button(frame, text="Sign In", font=("Times New Roman", 20), command=lambda:login(), fg="#741491")


#place

frame.pack()

#labels
title_lab.grid(row=0, column=0,columnspan=3, padx=10, pady=10)
user_lab.grid(row=1, column=0, padx=10, pady=10)
password_lab.grid(row=2, column=0, padx=10, pady=10)


#entry
user_ent.grid(row=1, column=1, padx=10, pady=10)
password_ent.grid(row=2, column=1, padx=10, pady=10)

#button
signin_but.grid(row=3, column=0, columnspan=3)



#functions

def read():
    file_path= "login.txt"
    with open(file_path, 'r') as f:
        contents = f.readlines()

        new_content=[]

        for line in contents:
            fields = line.split(",")
            fields[1] = fields[1].rstrip()
            new_content.append(fields)
        return new_content


logins = read()

def reset():
    global username
    global password

    username = None
    password = None
    user_ent.delete(0, tk.END)
    password_ent.delete(0, tk.END)





# get login
def login():
    global username
    global password
    global logged_in

    read()

    username = user_ent.get()
    password = password_ent.get()

    for line in logins:
        if line[0]==username and logged_in==False:
            if line[1]==password:
                logged_in = True
                window.quit()
            break
        else:
            messagebox.showwarning("Error", "Incorrect Username or Password")
            print("worked")
    reset()




    #check if username exist
    #if username exist
        #check if password matches username
    #if username does not exist
        #invalid username
    #if password doesnt match
        #invalid password
    #match
        #login

#create new account



window.mainloop()