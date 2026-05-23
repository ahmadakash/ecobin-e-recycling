from tkinter import *
from tkinter import ttk
from db import connect_db

def show_users(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    Label(frame, text="Users Information",
          font=("Times New Roman", 18),
          bg="#3a3a3a", fg="white").pack(pady=10)

    table_frame = Frame(frame, bg="#3a3a3a")
    table_frame.pack(fill=BOTH, expand=True)

    scroll_y = Scrollbar(table_frame)
    scroll_y.pack(side=RIGHT, fill=Y)

    tree = ttk.Treeview(table_frame, yscrollcommand=scroll_y.set, show="headings")

    tree['columns'] = ("ID", "Name", "Email", "Phone")

    tree.column("#0", width=0, stretch=NO)
    tree.column("ID", anchor=CENTER, width=50)
    tree.column("Name", anchor=W, width=150)
    tree.column("Email", anchor=W, width=200)
    tree.column("Phone", anchor=CENTER, width=120)

    tree.heading("ID", text="ID")
    tree.heading("Name", text="Full Name")
    tree.heading("Email", text="Email")
    tree.heading("Phone", text="Phone")

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT user_id, full_name, email, phone FROM users")

    for row in cursor.fetchall():
        tree.insert("", END, values=row)

    tree.pack(fill=BOTH, expand=True)
    scroll_y.config(command=tree.yview)