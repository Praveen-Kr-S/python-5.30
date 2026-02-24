#tkinter with db
import tkinter
import tkinter as t
import pymysql
from tkinter import messagebox
from PIL import ImageTk,Image

def sp(pg):
    pg.tkraise()

def register():
    name = rg_name.get()
    phone = rg_phone.get()
    email = rg_email.get()
    password = rg_pass.get()
    if not all([name,phone,email,password]):
        messagebox.showwarning("Field Issue","All Filed Are Required")
        return None

    db = pymysql.connect(user="root",host="localhost",port=3306,db="prem_tech",password="Spkr$328")
    cur = db.cursor()
    cur.execute("insert into users(name,email,phone,password) values(%s,%s,%s,%s)",(name,email,phone,password))
    db.commit()
    db.close()
    messagebox.showinfo("Register","Register Successed!😊")

def login():
    email = lg_email.get()
    password = lg_pass.get()

    if not all([email, password]):
        messagebox.showwarning("Field Issue", "All Filed Are Required")
        return None
    db = pymysql.connect(user="root", host="localhost", port=3306, db="prem_tech", password="Spkr$328")
    cur = db.cursor()
    cur.execute(" select * from users where email = %s and password = %s ",(email,password))
    if cur.fetchone():
        messagebox.showinfo("Login","Login Success😊")
        dg.tkraise()
    else:
        messagebox.showerror("Login Faild","Invailed Data..")
    db.commit()
    db.close()




main = t.Tk()
main.geometry("1920x1080")
main.config(background="blue")

container = t.Frame(main)
container.place(x=0,y=0,width=1920,height=1080)
container.config(background="green")

rg = t.Frame(container,bg="pink")
lg = t.Frame(container, bg="gray")
dg = t.Frame(container, bg="yellow")

for page in (rg,lg,dg):
    page.place(x=0,y=0,width=1920,height=1080)

#register
title = t.Label(rg,text="Register Form")
title.place(x=600,y=100)
title.config(bg="pink",fg="gray",font=("Arial",40))

t.Label(rg,text="User Name : ",bg="pink",fg="white",font=("Arial",25)).place(x=400,y=200)
rg_name = t.Entry(rg,bg="pink",fg="white",font=("Arial",25))
rg_name.place(x=600,y=200)

t.Label(rg,text="User Phone : ",bg="pink",fg="white",font=("Arial",25)).place(x=400,y=260)
rg_phone = t.Entry(rg,bg="pink",fg="white",font=("Arial",25))
rg_phone.place(x=600,y=260)

t.Label(rg,text="User Email : ",bg="pink",fg="white",font=("Arial",25)).place(x=400,y=320)
rg_email = t.Entry(rg,bg="pink",fg="white",font=("Arial",25))
rg_email.place(x=600,y=320)

t.Label(rg,text="Password : ",bg="pink",fg="white",font=("Arial",25)).place(x=400,y=380)
rg_pass = t.Entry(rg,bg="pink",fg="white",font=("Arial",25),show="*")
rg_pass.place(x=600,y=380)

t.Button(rg,text="Login Form",bg="gray",fg="white",font=("Arial",25),command=lambda:sp(lg)).place(x=500,y=450)
t.Button(rg,text="Register",bg="gray",fg="white",font=("Arial",25),command=register).place(x=750,y=450)


#login Page
t.Label(lg,text="Login Form",fg="blue",bg="gray",font=("Arial bold",40)).place(x=600,y=200)

t.Label(lg,text="User Email : ",bg="gray",fg="white",font=("Arial",25)).place(x=400,y=320)
lg_email = t.Entry(lg,bg="gray",fg="white",font=("Arial",25))
lg_email.place(x=600,y=320)

t.Label(lg,text="Password : ",bg="gray",fg="white",font=("Arial",25)).place(x=400,y=380)
lg_pass = t.Entry(lg,bg="gray",fg="white",font=("Arial",25),show="*")
lg_pass.place(x=600,y=380)
t.Button(lg,text="Register Form",bg="gray",fg="white",font=("Arial",25),command=lambda:sp(rg)).place(x=500,y=450)
t.Button(lg,text="Login",bg="gray",fg="white",font=("Arial",25),command=login).place(x=750,y=450)

#dashbord
t.Label(dg,text="Main Page",fg="blue",bg="gray",font=("Arial bold",40)).place(x=600,y=150)

img = Image.open(r"C:\Users\rajir\OneDrive\Pictures\dhoni.jpg")
img = img.resize((200,200))
pic = ImageTk.PhotoImage(image=img)
t.Label(dg,image=pic).place(x=400,y=350)
t.Button(dg,image=pic,command=lambda:sp(rg)).place(x=800,y= 350)



dg.tkraise()
main.mainloop()