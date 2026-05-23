import tkinter as tk
from tkinter import messagebox
import db

def load_register_ui(root, on_back, colors, fonts):
    frame = tk.Frame(root, bg=colors["white"], padx=40, pady=30, highlightthickness=1, highlightbackground="#ddd")
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Register", font=fonts["h1"], bg=colors["white"], fg=colors["primary"]).pack(pady=(0, 15))

    # Attributes: full_name, email, password, phone, address
    labels = ["Full Name", "Email", "Password", "Phone", "Address"]
    entries = {}

    for label in labels:
        tk.Label(frame, text=label, bg=colors["white"], font=fonts["body"]).pack(anchor="w")
        if label == "Password":
            ent = tk.Entry(frame, font=fonts["body"], width=35, show="*")
        else:
            ent = tk.Entry(frame, font=fonts["body"], width=35)
        ent.pack(pady=(0, 8))
        entries[label] = ent

    def handle_reg():
        if db.register_user(
            entries["Full Name"].get(),
            entries["Email"].get(),
            entries["Password"].get(),
            entries["Phone"].get(),
            entries["Address"].get()
        ):
            messagebox.showinfo("Success", "Registration successful! Please login.")
            on_back()

    tk.Button(frame, text="Sign Up", bg=colors["primary"], fg="white", font=fonts["h2"], 
              command=handle_reg, width=15, bd=0, cursor="hand2").pack(pady=10)
    
    tk.Button(frame, text="Back to Login", bg=colors["white"], fg=colors["secondary"], 
              font=fonts["body"], bd=0, cursor="hand2", command=on_back).pack()