import os 
import pypdf
import tkinter as tk
from tkinter import ttk 
from tkinter import filedialog

writer = pypdf.PdfWriter()
filename = ''
filenames = ''
name = ''
fdir = ''

def get_filename():
    global filenames, fdir
    filenames = filedialog.askopenfilenames()
    n = filenames[0].rfind('/')
    fdir = filenames[0][:n]
    return list(filenames),fdir

def merge():
    global filename,filenames
    for f in filenames:
        writer.append(f)
    writer.write(f"{filename}.pdf")


def set_name():
    global filename,fdir
    name = ent.get()
    filename = f'{fdir}/{name}'
    return filename


root = tk.Tk()

root.geometry('200x240')
root.resizable(False,False)
label1 = ttk.Label(text="Enter file name")
label1.pack()
ent = ttk.Entry()
ent.pack()
btn1 = ttk.Button(text = 'Set name',command=set_name)
btn1.pack(pady = 5)
label2 = ttk.Label(text="Select files")
label2.place(x=60,y=80)
btn = ttk.Button(text='...',command=get_filename,width=2)
btn.place(x=120,y=74)
btn_m = ttk.Button(text='Merge',command=merge)
btn_m.pack(pady = 30)


root.mainloop()