from tkinter import *
from tkinter import ttk
from db import connect_db

def show_complete(frame):
    # Clear previous widgets
    for widget in frame.winfo_children():
        widget.destroy()

    Label(frame, text="Completed Work Report",
          font=("Times New Roman", 18),
          bg="#3a3a3a", fg="white").pack(pady=10)

    table_frame = Frame(frame, bg="#3a3a3a")
    table_frame.pack(fill=BOTH, expand=True)

    # Scrollbar
    scroll_y = Scrollbar(table_frame)
    scroll_y.pack(side=RIGHT, fill=Y)

    # Treeview
    tree = ttk.Treeview(
        table_frame,
        columns=("Recycler ID", "Recycler Name", "Total Completed"),
        show="headings",  # ✅ THIS LINE REMOVES EMPTY COLUMN
        yscrollcommand=scroll_y.set
    )

    # Columns
    tree.column("Recycler ID", anchor=CENTER, width=120)
    tree.column("Recycler Name", anchor=W, width=200)
    tree.column("Total Completed", anchor=CENTER, width=150)

    # Headings
    tree.heading("Recycler ID", text="Recycler ID")
    tree.heading("Recycler Name", text="Recycler Name")
    tree.heading("Total Completed", text="Completed Requests")

    # Database Query (JOIN to get name + count)
    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT r.recycler_id, r.full_name, COUNT(w.request_id)
    FROM waste_requests w
    JOIN recyclers r ON w.recycler_id = r.recycler_id
    WHERE w.status = 'collected'
    GROUP BY r.recycler_id, r.full_name
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        tree.insert("", END, values=row)

    tree.pack(fill=BOTH, expand=True)
    scroll_y.config(command=tree.yview)