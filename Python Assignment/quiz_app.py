import tkinter as tk
from tkinter import messagebox
import random


questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "London", "Berlin", "Madrid"],
        "answer": "Paris"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "What color is the sky?",
        "options": ["Blue", "Red", "Green", "Yellow"],
        "answer": "Blue"
    }
]

random.shuffle(questions)

score = 0
index = 0

def load_question():
    global index
    if index < len(questions):
        q = questions[index]
        question_label.config(text=q["question"])
        var.set("") 
        for i in range(4):
            buttons[i].config(text=q["options"][i], value=q["options"][i])
    else:
        show_score()

def next_question():
    global index, score
    selected = var.get()
    if selected == "":
        messagebox.showwarning("Select one", "Please select an answer!")
        return

    correct = questions[index]["answer"]
    if selected == correct:
        score += 1
        messagebox.showinfo("Correct", "Good job! ✅")
    else:
        messagebox.showinfo("Wrong", f"Oops! ❌ The correct answer was: {correct}")
    index += 1
    load_question()

def show_score():
    messagebox.showinfo("Quiz Over", f"Your score is {score} out of {len(questions)}")
    root.destroy()


root = tk.Tk()
root.title("Simple Quiz")
root.geometry("400x300")

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=300)
question_label.pack(pady=20)

var = tk.StringVar()
buttons = []
for _ in range(4):
    b = tk.Radiobutton(root, text="", variable=var, value="", font=("Arial", 12), anchor="w")
    b.pack(fill="x", padx=20, pady=2)
    buttons.append(b)

next_btn = tk.Button(root, text="Next", command=next_question)
next_btn.pack(pady=20)

load_question()
root.mainloop()
