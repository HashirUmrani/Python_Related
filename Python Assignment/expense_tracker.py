import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    category TEXT,
    amount REAL,
    date TEXT
)
''')
conn.commit()

def add_entry():
    type_ = type_var.get()
    category = category_entry.get()
    amount = amount_entry.get()
    date = date_entry.get()

    if category == "" or amount == "" or date == "":
        messagebox.showwarning("Missing info", "Please fill in all fields.")
        return

    # Check if amount is all digits or digits with one dot
    if amount.replace('.', '', 1).isdigit() == False:
        messagebox.showerror("Invalid", "Amount must be a number.")
        return


    amount_val = float(amount)

    cursor.execute("INSERT INTO transactions (type, category, amount, date) VALUES (?, ?, ?, ?)",
                   (type_, category, amount_val, date))
    conn.commit()

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    refresh_table()

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, iid=row[0], values=row[1:])

def delete_entry():
    selected = tree.selection()
    if not selected:
        return
    for item in selected:
        cursor.execute("DELETE FROM transactions WHERE id = ?", (item,))
    conn.commit()
    refresh_table()

def show_report():
    cursor.execute("SELECT type, SUM(amount) FROM transactions GROUP BY type")
    data = cursor.fetchall()
    income = 0
    expense = 0
    for row in data:
        if row[0] == "Income":
            income = row[1]
        elif row[0] == "Expense":
            expense = row[1]
    balance = income - expense
    messagebox.showinfo("Monthly Report",
                        f"Income: ${income:.2f}\nExpense: ${expense:.2f}\nBalance: ${balance:.2f}")

root = tk.Tk()
root.title("Simple Expense Tracker")
root.geometry("850x600")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Type:").grid(row=0, column=0)
type_var = tk.StringVar(value="Expense")
type_menu = ttk.Combobox(frame, textvariable=type_var, values=["Income", "Expense"], width=10)
type_menu.grid(row=0, column=1)

tk.Label(frame, text="Category:").grid(row=0, column=2)
category_entry = tk.Entry(frame)
category_entry.grid(row=0, column=3)

tk.Label(frame, text="Amount:").grid(row=0, column=4)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=0, column=5)

tk.Label(frame, text="Date (YYYY-MM-DD):").grid(row=0, column=6)
date_entry = tk.Entry(frame)
date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
date_entry.grid(row=0, column=7)

add_button = tk.Button(frame, text="Add Entry", command=add_entry)
add_button.grid(row=0, column=8, padx=10)

tree = ttk.Treeview(root, columns=("Type", "Category", "Amount", "Date"), show="headings")
for col in ("Type", "Category", "Amount", "Date"):
    tree.heading(col, text=col)
tree.pack(pady=20, fill=tk.BOTH, expand=True)

btn_frame = tk.Frame(root)
btn_frame.pack()

delete_button = tk.Button(btn_frame, text="Delete Selected", command=delete_entry)
delete_button.pack(side=tk.LEFT, padx=10)

report_button = tk.Button(btn_frame, text="Show Monthly Report", command=show_report)
report_button.pack(side=tk.LEFT, padx=10)

refresh_table()
root.mainloop()
