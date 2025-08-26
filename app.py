import tkinter as tk
from tkinter import ttk
import sqlite3

# Create database and table
conn = sqlite3.connect('employees.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)''')
conn.commit()

# Functions for CRUD operations
def add_employee(name, department, salary):
    cursor.execute('INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)', (name, department, salary))
    conn.commit()
    refresh_table()

def update_employee(emp_id, name, department, salary):
    cursor.execute('UPDATE employees SET name=?, department=?, salary=? WHERE id=?', (name, department, salary, emp_id))
    conn.commit()
    refresh_table()

def delete_employee(emp_id):
    cursor.execute('DELETE FROM employees WHERE id=?', (emp_id,))
    conn.commit()
    refresh_table()

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute('SELECT * FROM employees')
    for row in cursor.fetchall():
        tree.insert('', tk.END, values=row)

# GUI Setup
root = tk.Tk()
root.title('Employee Management System')

# Input fields
name_var = tk.StringVar()
dept_var = tk.StringVar()
sal_var = tk.StringVar()

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text='Name').grid(row=0, column=0)
tk.Entry(frame, textvariable=name_var).grid(row=0, column=1)
tk.Label(frame, text='Department').grid(row=1, column=0)
tk.Entry(frame, textvariable=dept_var).grid(row=1, column=1)
tk.Label(frame, text='Salary').grid(row=2, column=0)
tk.Entry(frame, textvariable=sal_var).grid(row=2, column=1)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack()

tk.Button(button_frame, text='Add', command=lambda: add_employee(name_var.get(), dept_var.get(), float(sal_var.get()))).grid(row=0, column=0)
tk.Button(button_frame, text='Update', command=lambda: update_employee(tree.item(tree.focus())['values'][0], name_var.get(), dept_var.get(), float(sal_var.get()))).grid(row=0, column=1)
tk.Button(button_frame, text='Delete', command=lambda: delete_employee(tree.item(tree.focus())['values'][0])).grid(row=0, column=2)

# Table
cols = ('ID', 'Name', 'Department', 'Salary')
tree = ttk.Treeview(root, columns=cols, show='headings')
for col in cols:
    tree.heading(col, text=col)
tree.pack()

refresh_table()
root.mainloop()
