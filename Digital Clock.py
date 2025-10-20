import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")


def time():
    string = strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000, time)


label = tk.Label(root, font=('ALGERIAN', 50, 'bold'), background='yellow', foreground='black')
label.pack(anchor='center')
label1 = tk.Label(root, font=('arial', 20, 'bold'), background='black', foreground='white')
label1.pack(anchor='center')
label1.config(text='Pakistan time')
time()

root.mainloop()
