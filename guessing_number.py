import random
import tkinter as tk
num = random.randint(1,100)
attempts = 0
def check():
    global attempts,label,entry
    try:
        guess=int(entry.get())
        attempts += 1
        if(guess>num):
            label.config(text="Too high")
        elif(guess<num):
            label.config(text="Too low")
        else:
            label.config(text="correct Attempts:"+str(attempts))
    except:
        label.config(text="Enter valid number")
window = tk.Tk()
window.title("Guessing Game")
window.geometry("300x200")
title=tk.Label(window,text="Guess the Number(1-100)")
title.pack(pady=10)
entry = tk.Entry(window)
entry.pack(pady=10)
button = tk.Button(window,text="Check",command=check)
button.pack(pady=5)
label = tk.Label(window,text="")
label.pack(pady=10)
window.mainloop()
        


