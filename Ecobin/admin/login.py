from tkinter import *
from tkinter import messagebox
from db import connect_db
import dashboard


def login_action(email_entry, pass_entry, window):
    email = email_entry.get()
    password = pass_entry.get()

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM admins WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    result = cursor.fetchone()

    if result:
        window.destroy()
        dashboard.open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid Credentials")


def open_login():
    win = Tk()
    win.title("EcoBin Admin Login")
    win.geometry("450x550")
    win.configure(bg="#FFF8EC")

    # ================= CENTER CONTAINER =================
    container = Frame(win, bg="#FFF8EC")
    container.pack(expand=True)

    # ================= LOGIN CARD =================
    card = Frame(container, bg="#DCCCAC")
    card.pack(padx=40, pady=40)

    # ================= TITLE =================
    Label(card,
          text="ECOBIN",
          font=("Segoe UI", 22, "bold"),
          bg="#DCCCAC",
          fg="#546B41").pack(pady=(25, 5))

    Label(card,
          text="Admin Login Panel",
          font=("Segoe UI", 12),
          bg="#DCCCAC",
          fg="#3e4a3f").pack(pady=(0, 25))

    # ================= EMAIL =================
    Label(card,
          text="Email",
          font=("Segoe UI", 11, "bold"),
          bg="#DCCCAC",
          fg="#2f2f2f").pack(anchor="w", padx=30)

    email = Entry(card,
                  width=30,
                  font=("Segoe UI", 11),
                  bd=2,
                  relief="flat",
                  highlightthickness=1,
                  highlightbackground="#99AD7A",
                  highlightcolor="#546B41")
    email.pack(pady=(5, 15), padx=30, ipady=5)

    # ================= PASSWORD =================
    Label(card,
          text="Password",
          font=("Segoe UI", 11, "bold"),
          bg="#DCCCAC",
          fg="#2f2f2f").pack(anchor="w", padx=30)

    password = Entry(card,
                     width=30,
                     show="*",
                     font=("Segoe UI", 11),
                     bd=2,
                     relief="flat",
                     highlightthickness=1,
                     highlightbackground="#99AD7A",
                     highlightcolor="#546B41")
    password.pack(pady=(5, 20), padx=30, ipady=5)

    # ================= LOGIN BUTTON =================
    Button(card,
           text="LOGIN",
           bg="#546B41",
           fg="white",
           activebackground="#99AD7A",
           activeforeground="black",
           font=("Segoe UI", 12, "bold"),
           bd=0,
           padx=20,
           pady=10,
           cursor="hand2",
           command=lambda: login_action(email, password, win)
           ).pack(pady=(10, 25))

    win.mainloop()