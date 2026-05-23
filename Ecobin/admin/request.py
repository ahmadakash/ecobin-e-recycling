from tkinter import *
from tkinter import ttk, messagebox
from db import connect_db

def delete_selected(tree):
    selected = tree.focus()
    if not selected:
        return

    data = tree.item(selected, 'values')
    rid = data[0]

    confirm = messagebox.askyesno("Confirm", "Delete this request?")
    if not confirm:
        return

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM waste_requests WHERE request_id=%s", (rid,))
    db.commit()

    tree.delete(selected)

def show_requests(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    Label(frame, text="Waste Requests",
          font=("Times New Roman", 18),
          bg="#3a3a3a", fg="white").pack(pady=10)

    tree = ttk.Treeview(frame, show="headings")
    tree.pack(fill=BOTH, expand=True)

    tree['columns'] = ("ID", "User", "Type", "Status")

    for col in tree['columns']:
        tree.column(col, anchor=CENTER, width=120)
        tree.heading(col, text=col)

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT request_id, user_id, waste_type, status FROM waste_requests")

    for row in cursor.fetchall():
        tree.insert("", END, values=row)

    Button(frame, text="Delete Selected",
           bg="red", fg="white",
           command=lambda: delete_selected(tree)).pack(pady=10)