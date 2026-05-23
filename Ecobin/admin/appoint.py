from tkinter import *
from db import connect_db


def add_recycler(name, email, password, phone):
    db = connect_db()
    cursor = db.cursor()

    query = "INSERT INTO recyclers (full_name, email, password, phone) VALUES (%s,%s,%s,%s)"
    cursor.execute(query, (name.get(), email.get(), password.get(), phone.get()))
    db.commit()


def show_appoint(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    frame.configure(bg="#FFF8EC")

    # ================= CONTAINER =================
    container = Frame(frame, bg="#FFF8EC")
    container.pack(expand=True)

    # ================= CARD =================
    card = Frame(container, bg="#DCCCAC", bd=0)
    card.pack(padx=40, pady=40)

    # ================= TITLE =================
    Label(card,
          text="Appoint New Recycler",
          font=("Segoe UI", 18, "bold"),
          bg="#DCCCAC",
          fg="#2f2f2f").grid(row=0, column=0, columnspan=2, pady=(20, 10))

    Label(card,
          text="Enter recycler details below",
          font=("Segoe UI", 11),
          bg="#DCCCAC",
          fg="#3e4a3f").grid(row=1, column=0, columnspan=2, pady=(0, 20))

    # ================= FORM =================
    labels = ["Full Name", "Email", "Password", "Phone"]
    entries = []

    for i, text in enumerate(labels):
        Label(card,
              text=text,
              bg="#DCCCAC",
              fg="#2f2f2f",
              font=("Segoe UI", 11, "bold")
              ).grid(row=i+2, column=0, pady=10, padx=20, sticky="e")

        entry = Entry(card,
                      width=30,
                      font=("Segoe UI", 11),
                      bd=2,
                      relief="flat",
                      highlightthickness=1,
                      highlightbackground="#99AD7A",
                      highlightcolor="#546B41")
        entry.grid(row=i+2, column=1, pady=10, padx=20, ipady=5)

        entries.append(entry)

    # ================= BUTTON =================
    Button(card,
           text="Add Recycler",
           bg="#546B41",
           fg="white",
           activebackground="#99AD7A",
           activeforeground="black",
           font=("Segoe UI", 12, "bold"),
           bd=0,
           padx=20,
           pady=10,
           cursor="hand2",
           command=lambda: add_recycler(entries[0], entries[1], entries[2], entries[3])
           ).grid(row=6, column=0, columnspan=2, pady=25)