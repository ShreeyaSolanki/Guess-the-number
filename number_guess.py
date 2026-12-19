import random
import tkinter as tk
from tkinter import messagebox
secret_number=random.randint(1,100)
guesses=0
root=tk.Tk()
result_label = tk.Label(
    root,
    text="I'm thinking of a number from 1 to 100."
)
result_label.pack(pady=8)
guess_entry=tk.Entry(root,justify="center",font=("Areal",14))
guess_entry.pack(pady=5)
def check_guess():
    global guesses
    try:
        guess=int(guess_entry.get())
    except ValueError:
        messagebox.showwarning("Invalid Input","Enter a whole number.")
        return
    if not (1<=guess<=100):
        messagebox.showwarning("Out of range","Enter a number from 1 to 100.")
        return
    guesses+=1
    if guess<secret_number:
        result_label.config(text="Too low! Try again.")
    elif guess>secret_number:
        result_label.config(text="Too high! Try again.")
    else:
        result_label.config(text=f"Correct! You got it in {guesses} guesses")
        result_label.config(state="diabled")
    guess_entry.delete(0,tk.END)
def start_new_game():
    global secret_number,guesses
    secret_number=random.randint(1,100)
    guesses=0
root=tk.Tk()
root.title("Guess the number")
root.geometry("1000x1000")
root.resizable(False,False)
guess_button=tk.Button(root,text="Guess",command=check_guess)
guess_entry.bind("<Return>", lambda event: check_guess())
root.mainloop()