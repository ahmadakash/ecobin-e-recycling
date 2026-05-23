import tkinter as tk
from tkinter import messagebox, ttk
import db

def load_request_form(container, user_id, colors, fonts, on_success):
    for widget in container.winfo_children():
        widget.destroy()
    
    tk.Label(container, text="New Collection Request", font=fonts['h1'], 
             bg=colors['background'], fg=colors['text_dark']).pack(pady=20)

    # UI Fields matching PDF: waste_type, address, description [cite: 156, 157, 158]
    tk.Label(container, text="Waste Type", bg=colors['background'], fg=colors['text_dark'], font=fonts['body']).pack(anchor="w", padx=50)
    type_var = tk.StringVar(value="Plastic" ) 
    ttk.OptionMenu(container, type_var, "Plastic", "Paper", "Metal", "Electronic", "Organic").pack(fill="x", padx=50, pady=(0, 15))

    tk.Label(container, text="Pickup Address", bg=colors['background'], fg=colors['text_dark'], font=fonts['body']).pack(anchor="w", padx=50)
    addr_entry = tk.Entry(container, font=fonts['body'], bd=1, relief="solid")
    addr_entry.pack(fill="x", padx=50, pady=(0, 15), ipady=8)

    tk.Label(container, text="Description", bg=colors['background'], fg=colors['text_dark'], font=fonts['body']).pack(anchor="w", padx=50)
    desc_text = tk.Text(container, font=fonts['body'], height=5, bd=1, relief="solid")
    desc_text.pack(fill="x", padx=50, pady=(0, 20))

    def submit():
        if db.insert_request(user_id, type_var.get(), desc_text.get("1.0", "end-1c"), addr_entry.get()):
            messagebox.showinfo("EcoBin", "Request Sent Successfully!")
            on_success()

    tk.Button(container, text="Submit Request", bg=colors['primary'], fg="white", 
              font=fonts['h2'], bd=0, cursor="hand2", command=submit).pack(pady=10, ipadx=20, ipady=5)