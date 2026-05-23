import tkinter as tk
from tkinter import ttk
from db import connect_db

def open_complete(root,recycler_id):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Completed Requests",
             font=("Segoe UI", 16, "bold"),
             bg="#f5f6fa").pack(pady=10)

    columns = ("Request ID", "Name", "Waste", "Date")

    tree = ttk.Treeview(root, columns=columns, show="headings")
    tree.heading("Request ID", text="Request ID")
    tree.column("Request ID", width=50, anchor="center")

    tree.heading("Name", text="Name")
    tree.column("Name", width=150, anchor="w")

    tree.heading("Waste", text="Waste")
    tree.column("Waste", width=100, anchor="w")

    tree.heading("Date", text="Date")
    tree.column("Date", width=150, anchor="center")


    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center")

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT wr.request_id, u.full_name, wr.waste_type, wr.collected_date
    FROM waste_requests wr
    JOIN users u ON wr.user_id = u.user_id
    WHERE wr.recycler_id=%s AND wr.status='collected'
    """

    cursor.execute(query, (recycler_id,))

    for row in cursor.fetchall():
        tree.insert("", "end", values=row)