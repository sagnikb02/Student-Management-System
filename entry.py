# Start the main loop
import mysql.connector as sql
from tkinter import *
import tkinter.messagebox as mb
from tkinter import ttk
import tkinter as tk
import subprocess

# Creating the variables
headlabelfont = ("Calibri", 15, 'bold')
labelfont = ('Calibri', 14)
entryfont = ('Calibri', 14)


# Connecting to the Database where all information will be stored

con = sql.connect(host="localhost",user="root",password="bbit@123",database="sms" )
cursor = con.cursor()


cursor.execute(
"CREATE TABLE IF NOT EXISTS STUDENT3 (ADDMISSION_NO VARCHAR(20) NOT NULL PRIMARY KEY  , NAME VARCHAR(25), ADDRESS VARCHAR(50), CONTACT_NO VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), ROLL_NO VARCHAR(25), UID VARCHAR(20),PAYMENT_STATUS VARCHAR(25),FEES VARCHAR(20),QUATER VARCHAR(20))"
)

# Initializing the GUI window
main = tk.Tk()
main.title('INFOHUB')
main.iconbitmap("Main.ico")
main.geometry('1330x650')
main.resizable(0, 0)
main.config(bg="yellow")


img1 = PhotoImage(file="12.png")
label1 = Label(
    main    ,
    image=img1
)
label1.place(x=0, y=250)
# Creating the background and foreground color variables
lf_bg = '#A5D2C0' # bg color for the left_frame
screen_width = main.winfo_screenwidth()

screen_height = main.winfo_screenheight()

position_top= int(screen_height/2 - 650/2)

position_right = int(screen_width / 2- 1300/2)

main.geometry(f'{1330}x{650}+{position_right}+{position_top}')
# Creating the StringVar or IntVar variables
addid_strvar=StringVar()
name_strvar = StringVar()
address_strvar = StringVar()
contact_strvar = StringVar()
class_strvar = StringVar()
sec_strvar = StringVar()
roll_strvar=StringVar()
uid_strvar=StringVar()
pay_strvar=StringVar()
fee_strvar=StringVar()
qu_strvar=StringVar()

# Placing the components in the main window
Label(main, text="STUDENT MANAGEMENT SYSTEM", font='algerian', bg='SkyBlue').pack(side=TOP, fill=X)
left_frame = Frame(main, bg=lf_bg)
left_frame.place(x=0, y=24, height=650, width=400)
img = PhotoImage(file="gr.png")
label = Label(
    left_frame    ,
    image=img
)
label.place(x=-100, y=-150)
right_frame = Frame(main, bg="#E6C3FE" )
right_frame.place(x=400, y=24, height=490, width=930)

def search_by():
    con = sql.connect(
        host="localhost",
        user="root",
        password="bbit@123",
        database="sms"
        )
    cur = con.cursor()

# Collect data from user inputs
    search_column = search_combobox.get()
    search_value = field.get()

# Define a dictionary to map user input to valid column names
    valid_columns = {
        "Admission_no":"ADDMISSION_NO",
        "Name":"NAME",
        "Address":"ADDRESS",
        "Contact_number":"CONTACT_NO",
        "Class":"CLASS",
        "Section":"SECTION",
        "Roll_number" :"ROLL_NO",
        "UID":"UID",
        "Payment_status":"PAYMENT_STATUS",
        "Fees":"FEES",
        "Quater":"QUATER"
    }

# Check if the user-provided search column is valid
    if search_column in valid_columns:
    # Use parameterized query to prevent SQL injection
        query = f"SELECT * FROM student3 WHERE {valid_columns[search_column]} LIKE %s"
    
    # Include wildcard '%' for pattern matching
        search_value = f"%{search_value}%"
    
    # Execute the query with parameters
        cur.execute(query, (search_value,))


# Fetch the results



    rows = cur.fetchall()
    if len(rows) !=0:
        tree.delete(*tree.get_children())
        for row in rows:
            tree.insert('',END,values=row)
        con.commit()
    
    else:
        mb.showerror("Warning!","Data Not Found!")
    con.close()



search = ["Admission_no","Name","Address","Contact_number","Class","Section","Roll_number","UID","Payment_status","Fees","Quater"]
style = ttk.Style()
style.configure("Custom.TCombobox",font=("Microsoft YaHei UI Light",7))
search_combobox = ttk.Combobox(right_frame,values=search,state="readonly")
search_combobox.set("SEARCH BY")                
search_combobox.place(x=20,y=30)

field = Entry(right_frame,width=25, fg='black', bg='white', border=0, font=('Microsoft YaHei UI Light', 8))
field.place(x=170,y=31)

def on_button_hover(event):
    srh.config(bg='black', fg='white')

def on_button_leave(event):
    srh.config(bg='white', fg='black')

# Function to change button appearance when clicked
def on_button_click(event):
    srh.config(relief=tk.SUNKEN)
srh=tk.Button(
    right_frame,
    width=10,
    text='SEARCH',
    border=0,
    bg='white',
    cursor='hand2',
    fg='black',
    command=search_by
)
srh.place(x=330,y=30)
srh.bind("<Enter>", on_button_hover)
srh.bind("<Leave>", on_button_leave)
srh.bind("<ButtonPress-1>", on_button_click)
srh.bind("<ButtonRelease-1>", on_button_hover)



Label(left_frame, text="Enter details here!", font=("algerian",24,"bold"), bg="lightgreen").place(x=30, y=10)
# Placing components in the left frame
Label(left_frame, text="Admission_no", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=80)
Label(left_frame, text="Name", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30,y=120)
Label(left_frame, text="Address", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30,y=160)
Label(left_frame, text="Contact number", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=195)
Label(left_frame, text="Class ", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=230)
Label(left_frame, text="Section", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=265)
Label(left_frame, text="Roll number", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=300)
Label(left_frame, text="UID", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=335)
Label(left_frame, text="Payment status", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=375)
Label(left_frame, text="Fees", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=410)
Label(left_frame, text="Quater", font=("TimesNewRoman",12,"bold"), bg=lf_bg).place(x=30, y=445)
Entry(left_frame, width=19, textvariable=addid_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=80)
Entry(left_frame, width=19, textvariable=name_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=120)
Entry(left_frame, width=19, textvariable=address_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170,y=160)
Entry(left_frame, width=19, textvariable=contact_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170,y=195)
Entry(left_frame, width=19, textvariable=roll_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=305)
Entry(left_frame, width=19, textvariable=uid_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=340)
Entry(left_frame, width=19, textvariable=pay_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=375)
Entry(left_frame, width=19, textvariable=fee_strvar, font=("TimesNewRoman",12,),bg="#61C9A8",border=0).place(x=170, y=410)



otp=['1', "2",'3','4','5','6','7','8','9','10','11','12']
style=ttk.Style()
style.configure("Custom.TCombobox", font=("Microsoft YaHei UI Light",9))
bc=ttk.Combobox(left_frame, values=otp, state="readonly", textvariable=class_strvar)
bc.place(x=170, y=230, width=50)

otp1=['A','B','C','D']
bc=ttk.Combobox(left_frame, values=otp1, state="readonly", textvariable=sec_strvar)
bc.place(x=170, y=265, width=50)
otp2=['1st','2nd','3rd','4th']
bc=ttk.Combobox(left_frame, values=otp2, state="readonly", textvariable=qu_strvar)
bc.place(x=170, y=445, width=50)
# Placing components in the right frame

Label(right_frame, text='                                                                 Students Records                                                                                    ', font='Arial', bg='DarkBlue', fg='Orange').pack(side=TOP, fill=X)
tree = ttk.Treeview(right_frame, height=100, selectmode=BROWSE,
                   columns=('Add_ID', "Name", "Address", "Contact_number", "Class", "Section", "Roll number","UID","Payment status","Fees","Quater"))

Y_scroller = Scrollbar(tree, orient=VERTICAL, command=tree.yview)

Y_scroller.pack(side=RIGHT, fill=Y)
tree.config(yscrollcommand=Y_scroller.set)

tree.heading('Add_ID', text='Add_ID', anchor=CENTER)
tree.heading('Name', text='Name', anchor=CENTER)
tree.heading('Address', text='Address', anchor=CENTER)
tree.heading('Contact_number', text='Contact number', anchor=CENTER)
tree.heading('Class', text='Class', anchor=CENTER)
tree.heading('Section', text='Section', anchor=CENTER)
tree.heading('Roll number', text='Roll number', anchor=CENTER)
tree.heading('UID', text='UID', anchor=CENTER)
tree.heading('Payment status', text='Payment status', anchor=CENTER)
tree.heading('Fees', text='Fees', anchor=CENTER)
tree.heading('Quater', text='Quater', anchor=CENTER)


tree.column('#0', width=00, stretch=NO)
tree.column('#1', width=50, stretch=NO)
tree.column('#2', width=120, stretch=NO)
tree.column('#3', width=180, stretch=NO)
tree.column('#4', width=100, stretch=NO)
tree.column('#5', width=60, stretch=NO)
tree.column('#6', width=70, stretch=NO)
tree.column('#7', width=80, stretch=NO)
tree.column('#8', width=40, stretch=NO)
tree.column('#9', width=110, stretch=NO)
tree.column('#10', width=40, stretch=NO)
tree.column('#11', width=60, stretch=NO)
tree.place(y=55, relwidth=1, relheight=0.9, relx=0)



def add_record():
    global addid_strvar, name_strvar, address_strvar, contact_strvar, class_strvar, sec_strvar, roll_strvar,uid_strvar,pay_strvar,fee_strvar,qu_strvar
    add = addid_strvar.get()
    name = name_strvar.get()
    address = address_strvar.get()
    conc = contact_strvar.get()
    clss = class_strvar.get()
    sec = sec_strvar.get()
    roll = roll_strvar.get()
    uid=uid_strvar.get()
    pay=pay_strvar.get()
    fee=fee_strvar.get()
    qu=qu_strvar.get()
    if not add or not name or not address or not conc or not clss or not sec or not roll or not uid or not pay or not fee or not qu:
        mb.showerror('Error!', "Please enter all the details!")
    else:
        z = "INSERT INTO STUDENT3(ADDMISSION_NO,NAME,ADDRESS,CONTACT_NO,CLASS,SECTION,ROLL_NO,UID,PAYMENT_STATUS,FEES ,QUATER) VALUES('{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(add, name, address, conc, clss, sec, roll,uid,pay,fee,qu)
        try:
            cursor.execute(z)
            con.commit()
            mb.showinfo('Record inserted', f"Record of {name} is added")
        except sql.Error as e:
            if e.errno == 1062:
                mb.showerror("Error", "ADDMISSION NUMBER already exists")
            else:
                mb.showerror("Error", "Registration failed")
                print(e)

        

        
        display_records()


#function to display records
def display_records():
   tree.delete(*tree.get_children())
   cursor.execute('SELECT * FROM STUDENT3')
   data = cursor.fetchall()
   for records in data:
       tree.insert('', END, values=records)
#Function to add record

#Function to remove record
def remove_record():
   if not tree.selection():
       mb.showerror('Error!', 'Please select an item from the database')
   else:
       current_item = tree.focus()
       values = tree.item(current_item)
       selection = values["values"]
       tree.delete(current_item)
       cursor.execute('DELETE FROM student3 WHERE ADDMISSION_NO=%d' % selection[0])
       con.commit()
       mb.showinfo('Done', 'The record is deleted successfully.')
       display_records()

def reset_fields():
   global addid_strvar, name_strvar, address_strvar, contact_strvar, class_strvar, sec_strvar, roll_strvar,uid_strvar
   for i in ['addid_strvar', 'name_strvar', 'address_strvar', 'contact_strvar', 'class_strvar','sec_strvar','roll_strvar','uid_strvar','pay_strvar','fee_strvar','qu_strvar']:
       exec(f"{i}.set('')")

def fetch_data(event):
    try:
        cursor_row = tree.focus()
        content = tree.item(cursor_row)
        row = content['values']
        addid_strvar.set(row[0])
        name_strvar.set(row[1])
        address_strvar.set(row[2])
        contact_strvar.set(row[3])
        class_strvar.set(row[4])
        sec_strvar.set(row[5])
        roll_strvar.set(row[6])
        uid_strvar.set(row[7])
        pay_strvar.set(row[8])
        fee_strvar.set(row[9])
        qu_strvar.set(row[10])
    except Exception as e:
        addid_strvar.set("")


cursor = con.cursor()

# Collect data from user inputs
con = sql.connect(host="localhost",user="root",password="bbit@123",database="sms" )
cursor = con.cursor()

def on_button_hover(event):
    s.config(bg='#61C9A8', fg='black')
def on_button_leave(event):
    s.config(bg='white', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    s.config(relief=tk.SUNKEN)

s=Button(left_frame, text='Submit and Add Record', font=("Timesnewroman",12,"bold"),width=20,border=0,
    bg='white',
    cursor='hand2',
    fg='black',
    command=add_record,
    )
s.place(x=95, y=480)
s.bind("<Enter>", on_button_hover)
s.bind("<Leave>", on_button_leave)
s.bind("<ButtonPress-1>", on_button_click)
s.bind("<ButtonRelease-1>", on_button_hover)

def on_button_hover(event):
    d.config(bg="#4CE2B3", fg='black')
def on_button_leave(event):
    d.config(bg='white', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    d.config(relief=tk.SUNKEN)

d=Button(left_frame, text='Delete Record', font=("Timesnewroman",12,"bold"), command=remove_record, width=15,bg='white',
    cursor='hand2',
    fg='black',border=0)
d.place(x=30, y=520)
d.bind("<Enter>", on_button_hover)
d.bind("<Leave>", on_button_leave)
d.bind("<ButtonPress-1>", on_button_click)
d.bind("<ButtonRelease-1>", on_button_hover)


def update():
    global addid_strvar, name_strvar, address_strvar, contact_strvar, class_strvar, sec_strvar, roll_strvar,uid_strvar,pay_strvar,fee_strvar,qu_strvar
    add = addid_strvar.get()
    name = name_strvar.get()
    address = address_strvar.get()
    conc = contact_strvar.get()
    clss = class_strvar.get()
    sec = sec_strvar.get()
    roll = roll_strvar.get()
    uid=uid_strvar.get()
    pay=pay_strvar.get()
    fee=fee_strvar.get()
    qu=qu_strvar.get()
    if not add or not name or not address or not conc or not clss or not sec or not roll or not uid or not pay or not fee or not qu:
        mb.showerror('Error!', "Please enter all the details!")
    else:
        update_query = ("UPDATE student3 SET NAME = %s, ADDRESS = %s, CONTACT_NO = %s, CLASS = %s,  SECTION = %s, ROLL_NO = %s, UID = %s, PAYMENT_STATUS = %s, FEES = %s, QUATER = %s WHERE ADDMISSION_NO = %s")
        data = (name, address, conc, clss, sec, roll, uid, pay, fee, qu, add)
        try:
            con = sql.connect(host="localhost",user="root",password="bbit@123",database="sms" )
            cursor = con.cursor()
            cursor.execute(update_query, data)
            tree.delete(*tree.get_children())
            cursor.execute('SELECT * FROM STUDENT3')
            data = cursor.fetchall()
            for records in data:
                tree.insert('', END, values=records)

            con.commit()
            mb.showinfo("Successful","Record updated succesfully")
            
        except sql.Error as e:
            if e.errno == 1062:
                mb.showinfo("Error", "ADDMISSION NUMBER already exists")
            else:
               print(e)


display_records()



def on_button_hover(event):
    v.config(bg='#61C9A8', fg='black')
def on_button_leave(event):
    v.config(bg='white', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    v.config(relief=tk.SUNKEN)

v=Button(left_frame, text='Update Record', font=("Timesnewroman",12,"bold"), command=update, width=15,bg="white",border=0,cursor='hand2',
    fg='black',)
v.place(x=200, y=520)
v.bind("<Enter>", on_button_hover)
v.bind("<Leave>", on_button_leave)
v.bind("<ButtonPress-1>", on_button_click)
v.bind("<ButtonRelease-1>", on_button_hover)


r=Button(left_frame, text='Reset Field', font=("Timesnewroman",12,"bold"), command=reset_fields, width=20,bg="white",border=0)
r.place(x=95, y=560)
def on_button_hover(event):
    r.config(bg='#61C9A8', fg='black')
def on_button_leave(event):
    r.config(bg='white', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    r.config(relief=tk.SUNKEN)

r.bind("<Enter>", on_button_hover)
r.bind("<Leave>", on_button_leave)
r.bind("<ButtonPress-1>", on_button_click)
r.bind("<ButtonRelease-1>", on_button_hover)

def signup():
    try:
        main.destroy()
        pgname="python infomanager.py"
        subprocess.run(pgname,shell=True,check=True)

    except Exception as e:
        print(f"Error:{e}")


button2 = Button(right_frame,text="<Back to login Page ",width=15,pady=5,bg="#E6C3FE",fg="blue",cursor="hand2",border=0,command=signup,  font=("Timesnewroman",8))
button2.pack()
button2.place(relx=0.93,rely=0.08,anchor=CENTER)
def on_button_hover(event):
    button2.config(bg='#E6C3FE', fg='blue')
def on_button_leave(event):
    button2.config(bg='#E6C3FE', fg='blue')
# Function to change button appearance when clicked
def on_button_click(event):
    button2.config(relief=tk.SUNKEN)


button2.bind("<Enter>", on_button_hover)
button2.bind("<Leave>", on_button_leave)
button2.bind("<ButtonPress-1>", on_button_click)
button2.bind("<ButtonRelease-1>", on_button_hover)

tree.bind("<ButtonRelease-1>",fetch_data)

main.update()
main.mainloop()
