from tkinter import*
import tkinter.messagebox

me=Tk()
me.geometry('354x460')
me.title("CALCULATOR")
melabel = Label(me,text="CALCULATOR",bg='black',fg='white',font=("Gothic",14,'bold'))
melabel.pack(side=TOP)
me.config(background='black')

menu=Menu(me)
me.config(menu=menu)

def exitt():
    exit()

def abt():
    tkinter.messagebox.showinfo("WELCOME TO THE AUTHORS","THIS IS A GUI CALCULATOR")

subm1=Menu(menu)
menu.add_cascade(label="Advanced",menu=subm1)
menu.add_cascade(label="Trigonometric Functions",menu=subm1)
subm1.add_command(label="Leave")


subm2=Menu(menu)
menu.add_cascade(label="Options",menu=subm2)
subm2.add_command(label="About",command=abt)

subm3=Menu(menu)
menu.add_cascade(label="More",menu=subm3)
subm3.add_command(label="Exit",command=exitt)


textin=StringVar()
operator=""

def clickbut(number):      #lambda:clickbut(1)
    global operator
    operator=operator+str(number)
    textin.set(operator)
    
    
    
def equlbut():      
    global operator
    add=str(eval(operator))
    textin.set(add)
    operator=''

def equlbut():      
    global operator
    sub=str(eval(operator))
    textin.set(sub)
    operator=''

def equlbut():      
    global operator
    mul=str(eval(operator))
    textin.set(mul)
    operator=''

def equlbut():      
    global operator
    div=str(eval(operator))
    if div =! 0;
    
    textin.set(div)
    operator=''

def clrbut():
    textin.set('')

metext=Entry(me, font=("Algerian",12,"bold"), textvar=textin, width=25 ,bd=5 ,bg='light blue')
metext.pack()

but1=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(1), text="1", font=("Algerian",16,"bold"))
but1.place(x=10, y=100)

but2=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(2),text="2", font=("Algerian",16,"bold"))
but2.place(x=10, y=170)

but3=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(3), text="3", font=("Algerian",16,"bold"))
but3.place(x=10, y=240)

but4=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(4), text="4", font=("Algerian",16,"bold"))
but4.place(x=75, y=100)

but5=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(5), text="5", font=("Algerian",16,"bold"))
but5.place(x=75, y=170)

but6=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(6), text="6", font=("Algerian",16,"bold"))
but6.place(x=75, y=240)

but7=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(7), text="7", font=("Algerian",16,"bold"))
but7.place(x=140, y=100)

but8=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(8), text="8", font=("Algerian",16,"bold"))
but8.place(x=140, y=170)

but9=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(9), text="9", font=("Algerian",16,"bold"))
but9.place(x=140, y=240)

but0=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut(0), text="0", font=("Algerian",16,"bold"))
but0.place(x=10, y=310)

butdot=Button(me,padx=47, pady=14, bd=4, bg='black',fg='white', command=lambda:clickbut("."), text=".", font=("Algerian",16,"bold"))
butdot.place(x=80, y=310)

butpl=Button(me,padx=14,pady=14, bd=4, bg='black',fg='white', text="+", command=lambda:clickbut("+"),  font=("Algerian",16,"bold"))
butpl.place(x=210, y=100)

butsub=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', text="-", command=lambda:clickbut("-"),  font=("Algerian",16,"bold"))
butsub.place(x=210, y=170)

butml=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', text="*",  command=lambda:clickbut("*"),  font=("Algerian",16,"bold"))
butml.place(x=210, y=240)

butdiv=Button(me,padx=14, pady=14, bd=4, bg='black',fg='white', text="/", command=lambda:clickbut("/"),  font=("Algerian",16,"bold"))
butdiv.place(x=210, y=310)

butclear=Button(me,padx=14, pady=119, bd=4, bg='black',fg='white', text="CE", command=clrbut,  font=("Algerian",16,"bold"))
butclear.place(x=270, y=100)

butequal=Button(me,padx=151, pady=14, bd=4, bg='black',fg='white', command=equlbut, text="=", font=("Algerian",16,"bold")) 
butequal.place(x=10, y=380)
me.mainloop()