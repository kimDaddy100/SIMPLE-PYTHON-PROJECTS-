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
    #Addding the Edit menu and its components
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


def open_file():
    file = fd.askopenfilename(defaultextension='.txt', filetypes=[('All Files','*.*'), ("Text File", "*,txt*")])
    if file != '':
        root.title(f"{os.path.basename(file)}")
        text_area.delete(1.0, END)
        with open(file,"r") as file_:
            text_area.insert(1.0, file_.read())
            file_.close()
    else:
        file = None
        
def open_new_file():
    root.title("Untitled - PyEditor")
    text_area.delete(1.0, END)
    
def save_file():
    global text_area
    file = text_area.get(1.0, END)
    if file == '':
        file = None
    else:
        file = open(file, "w")
        file.write(text_area.get(1.0, END))
        file.close()
    
    if file is None:
        file = fd.asksaveasfilename(initialfile='Untitled.txt', defaultextension='.txt', filetypes=[("Text File","*.txt*"),("Word Document", '*,docx*'), ("PDF","*.pdf*")])
    else:
        file = open(file, "w")
        file.write(text_area.get(1.0, END))
        file.close()
def exit_application():
    root.destroy()
    
def copy_text():
    text_area.event_generate("<<Copy>>")
    
def cut_text():
    text_area.event_generate("<<Cut>>")
    
def paste_text():
    text_area.event_generate("<<Paste>>")
    
def select_all():
    text_area.event_generate("<<Control-Keypress-A>>")
    
def delete_last_char():
    text_area.event_generate("<<KP_Delete>>")
    
def about_pyeditor():
    mb.showinfo("About PyEditor","This is just another PyEditor; but its better tyhan all others")
    
def about_commands():
    commands = """
    under the file Menu:
    'New ' clears the entire text Area
    'Open' clears text and opens another file
    'Save as ' saves your file in the same / another 
    extension
    
    Under the Edit Menu:
    'copy' copies the selected text to your clipboard
    'Cut' cuts the selected text and removes it from the text area
    'Paste' pastes the copied/cut text
    'Select all' selects the entire text
    'Delete' deletes the last character
    """
    
    mb.showinfo(title="All Commands", message=commands, width=60, height=40)
    

    
    text_area = Text(root, font=("Times New Romans", 12))
    text_area.grid(sticky=NSEW)
    
    scroller = Scrollbar(text_area, orient=VERTICAL)
    scroller.pack(side=RIGHT, fill=Y)
    
    scroller.config(command=text_area.yview)
    text_area.config(yscrollcommand=scroller.set)
    
    
root.update()
root.mainloop()