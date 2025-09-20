import tkinter as tk
from tkinter import messagebox as mb
from tkinter import *
import mysql.connector as sql
from tkinter import ttk
import subprocess

con = sql.connect(host="localhost",user="root",password="bbit@123",database="sms" )
cur = con.cursor()

root=tk.Tk()
root.title("INFOHUB")
root.geometry('750x400')
root.title("INFO MANAGER")
root.iconbitmap("Main.ico")
img = PhotoImage(file="ptvw3.png")
label = Label(
    root,
    image=img
)
label.place(x=-2, y=0)

screen_width = root.winfo_screenwidth()

screen_height = root.winfo_screenheight()

position_top= int(screen_height/2 - 400/2)

position_right = int(screen_width / 2- 750/2)

root.geometry(f'{750}x{400}+{position_right}+{position_top}')

d= open("datafile.txt","r").read()

cur.execute("select * from student3 where ADDMISSION_NO = '{}'".format(d))
data2 = list(cur.fetchone())


Bframe=Frame(root,width=190,height=280,highlightbackground="black",highlightthickness=5)
Bframe.place(x=40,y=90)
canvasscroll=Canvas(Bframe,bg="lightyellow",width=190,height=280,border=2)
canvasscroll.pack(side="left",fill="both")

frame=Frame(canvasscroll,bg="lightyellow")

scrollbar = ttk.Scrollbar(Bframe,orient="vertical",command=canvasscroll.yview)
scrollbar.pack(side="right",fill=Y)

canvasscroll.config(yscrollcommand=scrollbar.set)
canvasscroll.create_window((0,0),window=frame,anchor="nw")
canvasscroll.bind("<Configure>", lambda event, canvas=canvasscroll: canvasscroll.configure(scrollregion=canvasscroll.bbox("y")))
def update_canvas(event):
    canvasscroll.config(scrollregion=canvasscroll.bbox("all"))

canvasscroll.bind("<Configure>", update_canvas)
def on_mousewheel(event):
    try:
        canvasscroll.yview_scroll(-1*(event.delta//120), "units")
    except Exception as e:
        pass

canvasscroll.bind("<Configure>", update_canvas)
root.bind("<MouseWheel>", on_mousewheel)






Label(frame,text = "  Your wards details",font=("fnt", 15),bg="lightyellow").pack(anchor="w")
Label(frame,text = "Admission Number:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[0],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Name:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[1],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Address:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[2],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Contact Number:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[3],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Class:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[4],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Section:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[5],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Roll Number:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[6],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "UID:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[7],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Payment Status:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
if data2[8]=="Paid" or data2[8]=="PAID":
    Label(frame,text=data2[8],font=("fnt", 12),fg="black",bg="lightgreen").pack(anchor="w")
else:
    Label(frame,text=data2[8],font=("fnt", 12),fg="black",bg="red").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Fees:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[9],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)
Label(frame,text = "Quater:",font=("fnt", 10),fg="#4f4f4f",bg="lightyellow").pack(anchor="w")
Label(frame,text=data2[10],font=("fnt", 12),fg="black",bg="lightyellow").pack(anchor="w")
canvas1=Canvas(frame,width=295,height=3,highlightthickness=0,bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0,2,195,2)


def signup():
    try:
        root.destroy()
        pgname="python parent_new.py"
        subprocess.run(pgname,shell=True,check=True)

    except Exception as e:
        print(f"Error:{e}")

button2 = Button(root,text="<Back to login Page ",width=20,pady=5,bg="#57a1f8",fg="black",cursor="hand2",border=0,command=signup,  font=("Timesnewroman",8,"bold"))
button2.pack()
button2.place(relx=0.88,rely=0.92,anchor=CENTER)
def on_button_hover(event):
    button2.config(bg='#61C9A8', fg='black')
def on_button_leave(event):
    button2.config(bg='#57a1f8', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    button2.config(relief=tk.SUNKEN)


button2.bind("<Enter>", on_button_hover)
button2.bind("<Leave>", on_button_leave)
button2.bind("<ButtonPress-1>", on_button_click)
button2.bind("<ButtonRelease-1>", on_button_hover)

root.mainloop()


