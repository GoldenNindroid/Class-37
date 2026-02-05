from tkinter import *

product_window = Tk()
product_window.title("product window")
product_window.geometry("300x500")

lbl_1 = Label(product_window, text="Enter your first number", fg="white", bg="#01947B")
lbl_2 = Label(product_window, text="Enter your second number", fg="white", bg="#661A66")
lbl_answer_display = Label(product_window, fg="white", bg="#E8D392")

entry_box_1 = Entry(product_window)
entry_box_2 = Entry(product_window)

def product():
    a = float(entry_box_1.get())
    b = float(entry_box_2.get())
    lbl_answer_display.config(text="> " + str(a * b))

button = Button(product_window, text="magic multiplication button", command=product)

lbl_1.pack()
entry_box_1.pack()
lbl_2.pack()
entry_box_2.pack()
button.pack()
lbl_answer_display.pack()

product_window.mainloop()