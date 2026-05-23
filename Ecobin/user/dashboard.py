import tkinter as tk
from tkinter import ttk
import db

def load_dashboard(container, user_id, colors, fonts):
    for widget in container.winfo_children():
        widget.destroy()
    
    tk.Label(container, text="My Waste Requests", font=fonts['h1'], 
             bg=colors['background'], fg=colors['text_dark']).pack(pady=(20, 10), padx=20, anchor="w")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", background="white", foreground=colors['text_dark'], 
                    fieldbackground="white", borderwidth=0, font=fonts['body'])
    style.map("Treeview", background=[('selected', colors['primary'])])

    columns = ("id", "type", "status", "date")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=15)
    
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())

    data = db.get_user_history(user_id)
    for item in data:
        # Applying color logic based on the ENUM status [cite: 90, 159]
        tree.insert("", tk.END, values=item)
    
    tree.pack(fill="both", expand=True, padx=20, pady=10)