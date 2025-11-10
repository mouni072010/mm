from tkinter import *


window = Tk()
window.title("Multiplication Application")
window.geometry("400x300")


lbl = Label(text="Let's Multiply!", fg="white", bg="#072F5F", height=1, width=300)

num1_lbl = Label(text="Enter First Number:", bg="#1BA8B5")
num1_entry = Entry()

num2_lbl = Label(text="Enter Second Number:", bg="#1BA8B5")
num2_entry = Entry()


def multi():
    try:
        n1 = float(num1_entry.get())
        num2 = float(num2_entry.get())
        product = n1 * num2
        text_box.delete("1.0", END)  
        text_box.insert(END, f"The product of {n1} and {num2} is: {product}")
    except ValueError:
        text_box.delete("1.0", END)
        text_box.insert(END, "Please enter valid numbers.")


text_box = Text(height=3)


btn = Button(text="Calculate", command=multi, height=1, bg="#05639D", fg="white")


lbl.pack()
num1_lbl.pack()
num1_entry.pack()
num2_lbl.pack()
num2_entry.pack()
btn.pack(pady=5)
text_box.pack()


window.mainloop()
