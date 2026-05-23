from tkinter import *
from tkinter import ttk
from db import connect_db

def show_recyclers(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    Label(frame, text="Recycler List",
          font=("Times New Roman", 18),
          bg="#3a3a3a", fg="white").pack(pady=10)

    tree = ttk.Treeview(frame, show="headings")
    tree.pack(fill=BOTH, expand=True)

    tree['columns'] = ("ID", "Name", "Email", "Phone", "Status")

    for col in tree['columns']:
        tree.column(col, anchor=CENTER, width=120)
        tree.heading(col, text=col)

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT recycler_id, full_name, email, phone, status FROM recyclers")

    for row in cursor.fetchall():
        tree.insert("", END, values=row)