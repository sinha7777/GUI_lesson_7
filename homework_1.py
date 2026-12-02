from tkinter import *
import random
import tkinter.font as font

root = Tk()
root.title("High or Low")
root.geometry("600x500")

def player_wins(num):
    label_2.config(text="You WIN!")
    label_5.config(text="Correct! Number was " + str(num))

def computer_wins(num):
    label_2.config(text="You LOSE!")
    label_5.config(text="Wrong! Number was " + str(num))

def get_number(choice):

    num = random.randint(1,10)

    if choice == "Low":
        if num <= 5:
            player_wins(num)
        else:
            computer_wins(num)

    if choice == "High":
        if num > 5:
            player_wins(num)
        else:
            computer_wins(num)

label_1 = Label(root,text="High or Low",font=font.Font(size=20),fg="Grey")
label_1.pack(pady=10)

label_2 = Label(root,text="Let's Start the Game....",fg="Green",font=font.Font(size=15))
label_2.pack(pady=10)

frame = Frame(root)
frame.pack()

label_3 = Label(frame,text="Computer picked a number (1-10)",
                fg="grey",font=font.Font(size=15))
label_3.grid(row=0,column=0,pady=10,columnspan=2)

btn_1 = Button(frame,text="Low (1-5)",bg="light green",command=lambda:get_number("Low"))
btn_1.grid(row=1,column=0,padx=8,pady=5)

btn_2 = Button(frame,text="High (6-10)",bg="salmon",command=lambda:get_number("High"))
btn_2.grid(row=1,column=1,padx=8,pady=5)

label_4 = Label(frame,text="Result:",fg="grey",font=font.Font(size=15))
label_4.grid(row=2,column=0,pady=10)

label_5 = Label(frame,text="Number Result:-",font=font.Font(size=12))
label_5.grid(row=3,column=0,columnspan=2,pady=10)

root.mainloop()