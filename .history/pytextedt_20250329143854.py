from tkinter import *
import tkinter.filedialog as fd 
import tkinter.messagebox as mb

from PIL import Image, ImageTk
import os

root = Tk()
root.title("New - PyEditor")
root.geometry('800x500')
root.resizable(0, 0)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

icon = ImageTk.PhotoImage(Image.open("C:/Users/HP/Downloads/editor.jpg"))
root.iconphoto(False, icon)

menu_bar = Menu(root)

#Adding the file Menu and its comonents to create python text Editor
file_menu=Menu(menu_bar, tearoff=False, activebackground='DodgerBlue')
    
file_menu.add_command(label="New", command=open_new_file)
file_menu.add_command(label="Open File", command=open_file)
file_menu.add_command(label="Save As", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Close File", command=exit_application)
    
menu_bar.add_cascade(label="File", menu=file_menu)
#Adding the Edit menu and its components
edit_menu = Menu(menu_bar, tearoff=False, activebackground='DodgerBlue')
    
edit_menu.add_command(label='Copy', command=copy_text)
edit_menu.add_command(label='Cut', command=cut_text)
edit_menu.add_command(label='Paste', command=paste_text)
edit_menu.add_separator()
edit_menu.add_command(label='Select All', command=select_all)
edit_menu.add_command(label='Delete', command=delete_last_char)
    
menu_bar.add_cascade(label="Edit", menu=edit_menu)
    
#Adding the help menu and its components
help_menu = Menu(menu_bar, tearoff = False, activebackground='DodgerBlue')
help_menu.add_command(label='About PyEditor',command = about_PyEditor)
help_menu.add_command(label='About Commands',command = about_commands)
    
menu_bar.add_cascade(label="Help", menu=help_menu)
    
root.config(menu=menu_bar)




    
text_area = Text(root, font=("Times New Romans", 12))
text_area.grid(sticky=NSEW)
    
scroller = Scrollbar(text_area, orient=VERTICAL)
scroller.pack(side=RIGHT, fill=Y)
    
scroller.config(command=text_area.yview)
text_area.config(yscrollcommand=scroller.set)
    
    
root.update()
root.mainloop()