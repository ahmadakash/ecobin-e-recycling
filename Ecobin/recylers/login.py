import tkinter as tk
from tkinter import messagebox
from db import connect_db


def open_login():
    root = tk.Tk()
    root.title("EcoBin Recycler Login")
    root.geometry("450x500")
    root.configure(bg="#FFF2E0")

    # ================= CENTER WRAPPER =================
    container = tk.Frame(root, bg="#FFF2E0")
    container.pack(expand=True)

    # ================= LOGIN CARD =================
    card = tk.Frame(container, bg="#C0C9EE")
    card.pack(padx=40, pady=40)

    # ================= TITLE =================
    tk.Label(card,
             text="EcoBin Recycler",
             font=("Segoe UI", 20, "bold"),
             bg="#C0C9EE",
             fg="#2f2f2f").pack(pady=(25, 5))

    tk.Label(card,
             text="Secure Login Panel",
             font=("Segoe UI", 11),
             bg="#C0C9EE",
             fg="#4b4b6a").pack(pady=(0, 20))

    # ================= LOGIN FUNCTION =================
    def login():
        email = email_entry.get()
        password = password_entry.get()

        db = connect_db()
        cursor = db.cursor()

        query = "SELECT recycler_id FROM recyclers WHERE email=%s AND password=%s AND status='active'"
        cursor.execute(query, (email, password))
        result = cursor.fetchone()

        if result:
            recycler_id = result[0]
            messagebox.showinfo("Success", "Login Successful!")

            root.destroy()
            import dashboard
            dashboard.open_dashboard(recycler_id)

        else:
            messagebox.showerror("Error", "Invalid Email or Password")

    # ================= EMAIL =================
    tk.Label(card,
             text="Email",
             font=("Segoe UI", 11, "bold"),
             bg="#C0C9EE",
             fg="#2f2f2f").pack(anchor="w", padx=30)

    email_entry = tk.Entry(card,
                           width=30,
                           font=("Segoe UI", 11),
                           bd=0,
                           relief="flat",
                           highlightthickness=2,
                           highlightbackground="#A2AADB",
                           highlightcolor="#898AC4")
    email_entry.pack(pady=(5, 15), padx=30, ipady=6)

    # ================= PASSWORD =================
    tk.Label(card,
             text="Password",
             font=("Segoe UI", 11, "bold"),
             bg="#C0C9EE",
             fg="#2f2f2f").pack(anchor="w", padx=30)

    password_entry = tk.Entry(card,
                              show="*",
                              width=30,
                              font=("Segoe UI", 11),
                              bd=0,
                              relief="flat",
                              highlightthickness=2,
                              highlightbackground="#A2AADB",
                              highlightcolor="#898AC4")
    password_entry.pack(pady=(5, 20), padx=30, ipady=6)

    # ================= LOGIN BUTTON =================
    tk.Button(card,
              text="LOGIN",
              bg="#898AC4",
              fg="white",
              activebackground="#A2AADB",
              activeforeground="#2f2f2f",
              font=("Segoe UI", 12, "bold"),
              bd=0,
              padx=25,
              pady=10,
              cursor="hand2",
              command=login).pack(pady=(10, 25))

    root.mainloop()