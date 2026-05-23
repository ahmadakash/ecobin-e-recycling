import tkinter as tk
from tkinter import messagebox
import db


def load_login_ui(root, on_success, on_register, colors, fonts):

    # FULL SCREEN BACKGROUND 
    bg = tk.Frame(root, bg=colors["background"])
    bg.pack(fill="both", expand=True)

    # ================= CENTER CARD =================
    frame = tk.Frame(
        bg,
        bg=colors["accent"],
        padx=50,
        pady=40,
        highlightthickness=0
    )
    frame.place(relx=0.5, rely=0.5, anchor="center")

    # ================= WELCOME NOTE =================
    tk.Label(
        frame,
        text="Welcome Back 👋",
        font=("Segoe UI", 20, "bold"),
        bg=colors["accent"],
        fg=colors["primary"]
    ).pack(pady=(0, 5))

    tk.Label(
        frame,
        text="Login to continue your EcoBin journey",
        font=fonts["body"],
        bg=colors["accent"],
        fg=colors["secondary"]
    ).pack(pady=(0, 20))

    # ================= FORM TITLE =================
    tk.Label(
        frame,
        text="User Login",
        font=fonts["h2"],
        bg=colors["accent"],
        fg=colors["primary"]
    ).pack(pady=(0, 20))

    # ================= EMAIL =================
    tk.Label(
        frame,
        text="Email",
        bg=colors["accent"],
        font=fonts["body"],
        fg=colors["primary"]
    ).pack(anchor="w")

    email_ent = tk.Entry(
        frame,
        font=fonts["body"],
        width=30,
        relief="flat",
        bg=colors["background"]
    )
    email_ent.pack(pady=(5, 15), ipady=6)

    # ================= PASSWORD =================
    tk.Label(
        frame,
        text="Password",
        bg=colors["accent"],
        font=fonts["body"],
        fg=colors["primary"]
    ).pack(anchor="w")

    pass_ent = tk.Entry(
        frame,
        font=fonts["body"],
        width=30,
        show="*",
        relief="flat",
        bg=colors["background"]
    )
    pass_ent.pack(pady=(5, 20), ipady=6)

    # ================= LOGIN FUNCTION =================
    def handle_login():
        user = db.login_user(email_ent.get(), pass_ent.get())
        if user:
            on_success(user)
        else:
            messagebox.showerror("Login Failed", "Invalid email or password")

    # ================= LOGIN BUTTON =================
    tk.Button(
        frame,
        text="Login",
        bg=colors["primary"],
        fg=colors["background"],
        font=fonts["h2"],
        command=handle_login,
        width=18,
        bd=0,
        cursor="hand2",
        activebackground=colors["secondary"]
    ).pack(pady=10)

    # ================= REGISTER LINK =================
    tk.Button(
        frame,
        text="New here? Create an account",
        bg=colors["accent"],
        fg=colors["primary"],
        font=fonts["body"],
        bd=0,
        cursor="hand2",
        command=on_register,
        activeforeground=colors["secondary"]
    ).pack(pady=(10, 0))