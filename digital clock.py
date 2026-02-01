import tkinter as tk
from time import strftime

root=tk.Tk()
root.title("digital clock")

def time():
     String=strftime('%H:%M:%S %p \n %D')

     label.config(text=String)
     label.after(1000,time)

label = tk.Label(root,font=('calibri',50,'bold'),background='red',foreground='black')
label.pack(anchor='center')

time()


root.mainloop()







               
