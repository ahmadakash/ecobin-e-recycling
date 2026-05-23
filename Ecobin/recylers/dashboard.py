import tkinter as tk
from tkinter import ttk, messagebox
from db import connect_db


def open_dashboard(recycler_id):
    root = tk.Tk()
    root.title("EcoBin Recycler Panel")
    root.geometry("1150x750")
    root.configure(bg="#FFF2E0")

    # ================= SIDEBAR =================
    sidebar = tk.Frame(root, bg="#898AC4", width=260)
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar,
             text="EcoBin",
             fg="#FFF2E0",
             bg="#898AC4",
             font=("Segoe UI", 20, "bold")).pack(pady=(35, 5))

    tk.Label(sidebar,
             text="Recycler Panel",
             fg="#FFF2E0",
             bg="#898AC4",
             font=("Segoe UI", 11)).pack(pady=(0, 30))

    # ================= MAIN =================
    main = tk.Frame(root, bg="#FFF2E0")
    main.pack(side="right", fill="both", expand=True)

    def clear_main():
        for w in main.winfo_children():
            w.destroy()

    def logout():
        root.destroy()

    # ================= HOME =================
    def show_home():
        clear_main()

        container = tk.Frame(main, bg="#FFF2E0")
        container.pack(expand=True)

        card = tk.Frame(container, bg="#C0C9EE")
        card.pack(padx=50, pady=50)

        tk.Label(card,
                 text="Welcome to EcoBin Recycler Panel",
                 font=("Segoe UI", 18, "bold"),
                 bg="#C0C9EE",
                 fg="#2f2f2f").pack(pady=(25, 10))

        tk.Label(card,
                 text="Manage waste collection efficiently and smoothly",
                 font=("Segoe UI", 11),
                 bg="#C0C9EE",
                 fg="#4b4b6a").pack(pady=(0, 20))
           
        instructions = """
• VIEW REQUESTS → Assigned waste collection tasks  
• MARK COMPLETED → Update collected waste  
• TRACK HISTORY → View completed work  
• WORK MANAGEMENT → Keep workflow organized  

--------------------------------------------

✔ Follow assigned tasks properly  
✔ Update status immediately  
✔ Maintain system accuracy  
"""

        tk.Label(card,
                 text=instructions,
                 justify="left",
                 bg="#EAE0CF",
                 fg="#213448",
                 font=("Segoe UI", 11),
                 padx=30,
                 pady=20).pack()

        tk.Button(card,
                  text="Go to Dashboard",
                  bg="#547792",
                  fg="#EAE0CF",
                  activebackground="#94B4C1",
                  activeforeground="#213448",
                  font=("Segoe UI", 11, "bold"),
                  bd=0,
                  padx=25,
                  pady=10,
                  cursor="hand2",
                  command=show_dashboard).pack(pady=(10, 25))
        

    # ================= DASHBOARD =================
    def show_dashboard():
        clear_main()

        tk.Label(main,
                 text="Dashboard",
                 font=("Segoe UI", 18, "bold"),
                 bg="#FFF2E0",
                 fg="#2f2f2f").pack(pady=(15, 10))

        def mark_done():
            selected = tree.focus()
            if not selected:
                messagebox.showwarning("Warning", "Select a request first")
                return

            data = tree.item(selected, "values")
            request_id = data[0]

            db = connect_db()
            cursor = db.cursor()

            cursor.execute("""
                UPDATE waste_requests
                SET status='collected', recycler_id=%s, collected_date=NOW()
                WHERE request_id=%s
            """, (recycler_id, request_id))

            db.commit()
            messagebox.showinfo("Success", "Marked as Completed")
            load_data()

        tk.Button(main,
                  text="✔ Mark as Completed",
                  bg="#898AC4",
                  fg="#FFF2E0",
                  activebackground="#A2AADB",
                  activeforeground="#2f2f2f",
                  font=("Segoe UI", 11, "bold"),
                  bd=0,
                  padx=20,
                  pady=8,
                  command=mark_done).pack(pady=10)

        # ================= STYLE =================
        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
            background="#C0C9EE",
            foreground="#2f2f2f",
            rowheight=36,
            fieldbackground="#C0C9EE",
            font=("Segoe UI", 10)
        )

        style.configure("Treeview.Heading",
            background="#A2AADB",
            foreground="#2f2f2f",
            font=("Segoe UI", 11, "bold")
        )

        style.map("Treeview",
            background=[("selected", "#898AC4")],
            foreground=[("selected", "#FFF2E0")]
        )

        # ================= TREE =================
        tree_frame = tk.Frame(main, bg="#FFF2E0")
        tree_frame.pack(fill="x", padx=20, pady=10)

        columns = ("ID", "Name", "Address", "Waste", "Phone", "Status")

        tree = ttk.Treeview(tree_frame,
                            columns=columns,
                            show="headings",
                            height=8)

        # FIXED WIDTHS
        tree.column("ID", width=60, anchor="center")
        tree.column("Name", width=160, anchor="w")
        tree.column("Address", width=240, anchor="w")
        tree.column("Waste", width=120, anchor="center")
        tree.column("Phone", width=150, anchor="center")
        tree.column("Status", width=120, anchor="center")

        for col in columns:
            tree.heading(col, text=col)

        tree.pack(fill="x")

        # ================= DETAILS =================
        details_frame = tk.Frame(main, bg="#C0C9EE")
        details_frame.pack(fill="both", expand=True, padx=20, pady=15)

        details_text = tk.Label(details_frame,
                                text="Select a request to view details",
                                bg="#C0C9EE",
                                fg="#2f2f2f",
                                font=("Segoe UI", 11),
                                justify="left",
                                anchor="w")
        details_text.pack(padx=20, pady=20)

        def load_data():
            for i in tree.get_children():
                tree.delete(i)

            db = connect_db()
            cursor = db.cursor()

            cursor.execute("""
                SELECT wr.request_id, u.full_name, wr.address,
                       wr.waste_type, u.phone, wr.status
                FROM waste_requests wr
                JOIN users u ON wr.user_id = u.user_id
                WHERE wr.status IN ('pending','assigned')
            """)

            for row in cursor.fetchall():
                tree.insert("", "end", values=row)

        def show_details(event):
            sel = tree.focus()
            if sel:
                d = tree.item(sel, "values")
                details_text.config(text=f"""
ID: {d[0]}
Name: {d[1]}
Address: {d[2]}
Waste: {d[3]}
Phone: {d[4]}
Status: {d[5]}
""")

        tree.bind("<<TreeviewSelect>>", show_details)

        load_data()

    # ================= COMPLETED =================
    def show_completed():
        clear_main()

        tk.Label(main,
                 text="Completed Requests",
                 font=("Segoe UI", 18, "bold"),
                 bg="#FFF2E0",
                 fg="#2f2f2f").pack(pady=15)

        columns = ("ID", "Name", "Address", "Waste", "Phone", "Date")

        tree = ttk.Treeview(main,
                            columns=columns,
                            show="headings",
                            height=13)

        tree.column("ID", width=60, anchor="center")
        tree.column("Name", width=150, anchor="w")
        tree.column("Address", width=220, anchor="w")
        tree.column("Waste", width=120, anchor="center")
        tree.column("Phone", width=150, anchor="center")
        tree.column("Date", width=180, anchor="center")

        for col in columns:
            tree.heading(col, text=col)

        tree.pack(fill="both", expand=True, padx=20, pady=10)

        db = connect_db()
        cursor = db.cursor()

        cursor.execute("""
            SELECT wr.request_id, u.full_name, wr.address,
                   wr.waste_type, u.phone, wr.collected_date
            FROM waste_requests wr
            JOIN users u ON wr.user_id = u.user_id
            WHERE wr.recycler_id=%s AND wr.status='collected'
        """, (recycler_id,))

        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    # ================= SIDEBAR =================
    def btn(text, cmd):
        return tk.Button(sidebar,
                         text=text,
                         command=cmd,
                         bg="#A2AADB",
                         fg="#2f2f2f",
                         activebackground="#C0C9EE",
                         activeforeground="#2f2f2f",
                         font=("Segoe UI", 11, "bold"),
                         bd=0,
                         padx=15,
                         pady=14)

    btn("🏠 Home", show_home).pack(fill="x", pady=10, padx=20)
    btn("📦 Dashboard", show_dashboard).pack(fill="x", pady=10, padx=20)
    btn("✅ Completed", show_completed).pack(fill="x", pady=10, padx=20)
    btn("🚪 Logout", logout).pack(fill="x", pady=10, padx=20)

    show_home()
    root.mainloop()