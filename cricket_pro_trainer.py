import tkinter as tk
from tkinter import messagebox

def save_stats():
    runs = runs_entry.get()
    wickets = wickets_entry.get()
    hours = hours_entry.get()

    result = f"""
Player: Future Cricketer
Age: 13
Role: All-Rounder

Runs Scored: {runs}
Wickets Taken: {wickets}
Training Hours: {hours}

Goal: Score Centuries and Become Professional!
"""

    output_label.config(text=result)

    with open("cricket_progress.txt", "a") as file:
        file.write(result + "\n------------------\n")

    messagebox.showinfo("Saved", "Training data saved!")

root = tk.Tk()
root.title("Cricket Pro Trainer")
root.geometry("500x500")

title = tk.Label(root, text="🏏 Cricket Pro Trainer", font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Runs Scored Today").pack()
runs_entry = tk.Entry(root)
runs_entry.pack()

tk.Label(root, text="Wickets Taken Today").pack()
wickets_entry = tk.Entry(root)
wickets_entry.pack()

tk.Label(root, text="Training Hours").pack()
hours_entry = tk.Entry(root)
hours_entry.pack()

save_btn = tk.Button(root, text="Save Progress", command=save_stats)
save_btn.pack(pady=10)

output_label = tk.Label(root, text="", justify="left")
output_label.pack(pady=20)

root.mainloop()
