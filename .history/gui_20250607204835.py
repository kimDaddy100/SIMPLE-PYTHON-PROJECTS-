'''
#CREATING LABELS AND BUTTONS
from tkinter import*
window=Tk()
window.geometry("300x300")
window.title("Welcome")

labell=Label(window,text="Welcome to Tkinter",fg='white',bg='black',relief="solid",font=("arial",16,"bold"))
labell.pack()

button1=Button(window,text="Apply",fg='red',bg='black',relief=RIDGE,font=("Gill Sans MT",16,"bold")) #relief options GROOVE,RIDGE,SUNKEN,RAISED
button1.place(x=100,y=100)

window.mainloop()
'''
'''
# CREATING A BASIC STRUCTURE OF A FORM WITH BUTTONS AND LABELS
from tkinter import*
window=Tk()
window.geometry("500x500")
window.title("REGISTRATION FORM")

def printt():
    print("Demo tkinter")

def exit1():
    exit()

label1=Label(window,text="REGISTRATION FORM",relief="solid",width=20,font=("New Times Romans",15,"bold"))
label1.place(x=90,y=55)

label2=Label(window,text="FIRST_NAME : ",width=20,font=("New Times Romans",10,"bold"))
label2.place(x=80,y=135)

label3=Label(window,text="LAST_NAME : ",width=20,font=("New Times Romans",10,"bold"))
label3.place(x=80,y=180)

b1 = Button(window,text="LOGIN",width=12,bg='green',fg='white',command=printt)
b1.place(x=150,y=380)

b2 = Button(window,text="QUIT",width=12,bg='green',fg='white',command=exit1)
b2.place(x=300,y=380)

window.mainloop()
'''
# CREATING ENTRY WIDGETS, DROPDOWNS, AND IMAGES
# ADDING CHECKBOXES, RADIOBUTTONS AND MESSAGEBOXES TO OUR REGISTRATION FORM

from tkinter import*
import tkinter.messagebox
'''
from PIL import Image,ImageTk
'''
root = Tk()
root.geometry('500x600')
root.title("Registration Form")

'''
imge=image.open("C://Users//HP//Desktop//PYTHON//GUI//Best team.jpg")
photo=imageTk.PhotoImage(imge)

lab = label(image=photo)
lab.pack()
'''
menu=Menu(root)
root.config(menu=menu, bg='black')

def exitt():
    exit()
    
def abt():
    tkinter.messagebox.showinfo("Welcome to authors","This demo is for menu fields")
    
subm1=Menu(menu)
menu.add_cascade(label="File",menu=subm1)
subm1.add_command(label="Exit",command=exitt)


subm2=Menu(menu)
menu.add_cascade(label="Options",menu=subm2)
subm2.add_command(label="About",command=abt)




fn=StringVar()
ln=StringVar()
dob=StringVar()
var=StringVar()
var_c1=StringVar()
var_c2=StringVar()
radio_var=StringVar() 

def printt():
    first=fn.get()
    sec=ln.get()
    dob1=dob.get()
    var1=var.get()
    var3=var_c1
    var3=var_c1
    var4=radio_var.get()
    print(f"Your FullName is {first}{sec}")
    print(f"Your Age is {dob1}")
    print(f"Your Country is {var1}")
    print(f"Your code Language is {var3}")
    print(f"Your Gender is {var4}")
    tkinter.messagebox.showinfo("Welcome", 'User successfully signed in')
    
def second_win():
    window=Tk()
    window.title("Welcome to the second window")
    window.geometry('250x200')
    label_02=Label(window,text='Registration Complete',relief="solid",font=("New Times Romans",15,"bold")).place(x=45, y=85)
    but_01= Button(window,text="Demo",width=12,bg='green',fg='white',command=abt).place(x=90, y=120)
    
    
def exitt():
    exit()

label_0=Label(root,text="REGISTRATION FORM",relief="solid",width=20,font=("New Times Romans",15,"bold"))
label_0.place(x=90, y=150)

label_1=Label(root,text="FIRST_NAME : ",width=20,font=("New Times Romans",10,"bold"))
label_1.place(x=80, y=240)


entry_1 = Entry(root,textvar=fn)
entry_1.place(x=240, y=242)


label_2=Label(root,text="LAST_NAME : ",width=20,font=("New Times Romans",10,"bold"))
label_2.place(x=80, y=280)

entry_2 = Entry(root,textvar=ln)
entry_2.place(x=240, y=282)


label_3=Label(root,text="DOB : ",width=20,font=("New Times Romans",10,"bold"))
label_3.place(x=80, y=320)


entry_3 = Entry(root,textvar=dob)
entry_3.place(x=240, y=322)


label_3=Label(root,text="Country : ",width=20,font=("New Times Romans",10,"bold"))
label_3.place(x=80, y=370)

var=StringVar()

list1=['India','Uganda','Jamaica']
droplist=OptionMenu(root,var,*list1)
var.set("Select Country")
droplist.config(width=15)
droplist.place(x=230, y=370)


label_4=Label(root,text="Code Language : ",width=20,font=("New Times Romans",10,"bold"))
label_4.place(x=80, y=420)

c1=Checkbutton(root,text="Java",variable=var_c1).place(x=235, y=420)
c1=Checkbutton(root,text="Python",variable=var_c2).place(x=295, y=420)

r1=Radiobutton(root,text='MALE',variable=radio_var,value="MALE").place(x=240, y=470)
r2=Radiobutton(root,text='FEMALE',variable=radio_var,value="FEMALE").place(x=300, y=470)

label_5=Label(root,text="Gender : ",width=20,font=("New Times Romans",10,"bold"))
label_5.place(x=80, y=470)


b1 = Button(root,text="SIGN_UP",width=12,bg='green',fg='white',command=printt)
b1.place(x=150,y=550)

b2 = Button(root,text="QUIT",width=12,bg='green',fg='white',command=exitt)
b2.place(x=300,y=550)

b3 = Button(root,text="LOGIN",width=12,bg='green',fg='white',command=second_win)
b3.place(x=220,y=590)


root.mainloop()












































