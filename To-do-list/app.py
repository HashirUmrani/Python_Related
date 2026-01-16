import tkinter as tk
from tkinter import messagebox

# Initializing the main window
root = tk.Tk()
root.title("📝 To-Do List")
root.geometry("400x500")
root.config(bg="#f5f5f5")

# List to store tasks
tasks = []

# Function to update the task listbox
def update_listbox():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

# Adding a new task
def add_task():
    task = task_entry.get()
    if task:
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Deleting selected task
def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        del tasks[selected]
        update_listbox()
    except IndexError:
        messagebox.showerror("Error", "Please select a task to delete!")

# Editing selected task
def update_task():
    try:
        selected = task_listbox.curselection()[0]
        new_task = task_entry.get()
        if new_task:
            tasks[selected] = new_task
            update_listbox()
            task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter the new task text!")
    except IndexError:
        messagebox.showerror("Error", "Please select a task to update!")

# ------------------- UI Layout -------------------

# Heading
title = tk.Label(root, text="📝 My To-Do List", font=("Helvetica", 18, "bold"), bg="#f5f5f5", fg="#333")
title.pack(pady=10)

# Task Entry Frame
entry_frame = tk.Frame(root, bg="#f5f5f5")
entry_frame.pack(pady=10)

task_entry = tk.Entry(entry_frame, width=25, font=("Helvetica", 14))
task_entry.grid(row=0, column=0, padx=10)

add_btn = tk.Button(entry_frame, text="Add", command=add_task, bg="#4caf50", fg="white", padx=10)
add_btn.grid(row=0, column=1)

# Task Listbox
task_frame = tk.Frame(root, bg="#f5f5f5")
task_frame.pack()

task_listbox = tk.Listbox(task_frame, width=35, height=10, font=("Helvetica", 12), bd=0, fg="#333", selectbackground="#cce7ff")
task_listbox.pack(pady=10)

# Control Buttons
btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=5)

update_btn = tk.Button(btn_frame, text="Update", command=update_task, bg="#2196f3", fg="white", padx=15)
update_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(btn_frame, text="Delete", command=delete_task, bg="#f44336", fg="white", padx=15)
delete_btn.grid(row=0, column=1, padx=10)

# Footer
footer = tk.Label(root, text="Created with ❤️ by Hashir", font=("Helvetica", 9), bg="#f5f5f5", fg="#999")
footer.pack(side=tk.BOTTOM, pady=10)

# Run the app
root.mainloop()
