from tkinter import *
from tkinter import ttk
import user, recycler, request, complete, appoint


def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def apply_style():
    style = ttk.Style()
    style.theme_use("default")

    style.configure("Treeview",
        background="#FFF8EC",
        foreground="#2f2f2f",
        rowheight=32,
        fieldbackground="#FFF8EC",
        font=("Segoe UI", 10)
    )

    style.configure("Treeview.Heading",
        background="#546B41",
        foreground="white",
        font=("Segoe UI", 11, "bold")
    )

    style.map("Treeview",
        background=[("selected", "#99AD7A")]
    )


def open_dashboard():
    win = Tk()
    win.title("EcoBin Admin Panel")
    win.geometry("1100x680")
    win.configure(bg="#FFF8EC")

    # ================= SIDEBAR =================
    left = Frame(win, bg="#546B41", width=260)
    left.pack(side=LEFT, fill=Y)

    Label(left,
          text="EcoBin",
          bg="#546B41",
          fg="#FFF8EC",
          font=("Segoe UI", 20, "bold")).pack(pady=(30, 5))

    Label(left,
          text="Admin Dashboard",
          bg="#546B41",
          fg="#DCCCAC",
          font=("Segoe UI", 11)).pack(pady=(0, 25))

    # ================= MAIN AREA =================
    right = Frame(win, bg="#FFF8EC")
    right.pack(side=RIGHT, expand=True, fill=BOTH)

    # ================= HOME =================
    def show_home():
        clear_frame(right)

        container = Frame(right, bg="#FFF8EC")
        container.pack(expand=True)

        card = Frame(container, bg="#DCCCAC", bd=0)
        card.pack(pady=50, padx=50)

        Label(card,
              text="Welcome to EcoBin Admin Panel",
              font=("Segoe UI", 20, "bold"),
              bg="#DCCCAC",
              fg="#2f2f2f").pack(pady=(25, 10))

        Label(card,
              text="Manage your system efficiently and smoothly",
              font=("Segoe UI", 12),
              bg="#DCCCAC",
              fg="#3e4a3f").pack(pady=(0, 20))

        instructions = """
                    • USERS → Manage all registered users  
                    • RECYCLERS → View recycler details  
                    • REQUESTS → Monitor pickup requests  
                    • COMPLETED → Track finished work  
                    • APPOINT → Assign recyclers  

                    --------------------------------------------

                    ✔ Keep records updated  
                    ✔ Assign tasks properly  
                    ✔ Monitor system regularly  
                    """

        Label(card,
              text=instructions,
              justify=LEFT,
              bg="#DCCCAC",
              fg="#2f2f2f",
              font=("Segoe UI", 11),
              padx=30,
              pady=20).pack()

    # ================= LOAD FUNCTIONS =================
    def load_user():
        clear_frame(right)
        user.show_users(right)

    def load_recycler():
        clear_frame(right)
        recycler.show_recyclers(right)

    def load_request():
        clear_frame(right)
        request.show_requests(right)

    def load_complete():
        clear_frame(right)
        complete.show_complete(right)

    def load_appoint():
        clear_frame(right)
        appoint.show_appoint(right)

    def logout():
        win.destroy()
        


    # ================= BUTTON STYLE =================
    def create_btn(text, cmd):
        return Button(left,
                      text=text,
                      command=cmd,
                      bg="#99AD7A",
                      fg="#2f2f2f",
                      activebackground="#DCCCAC",
                      activeforeground="black",
                      font=("Segoe UI", 12, "bold"),
                      bd=0,
                      relief="flat",
                      padx=20,
                      pady=15,
                      anchor="w",
                      cursor="hand2")

    # ================= BUTTONS =================
    btn_frame = Frame(left, bg="#546B41")
    btn_frame.pack(fill=X, padx=15)

    create_btn("🏠  Home", show_home).pack(fill=X, pady=8)
    create_btn("👤  Users", load_user).pack(fill=X, pady=8)
    create_btn("♻️  Recyclers", load_recycler).pack(fill=X, pady=8)
    create_btn("📦  Requests", load_request).pack(fill=X, pady=8)
    create_btn("✅  Completed Work", load_complete).pack(fill=X, pady=8)
    create_btn("📌  Appoint Recycler", load_appoint).pack(fill=X, pady=8)

    Label(left, bg="#546B41").pack(expand=True)

    create_btn("🚪  Logout", logout).pack(fill=X, pady=15)

    # ================= START =================
    apply_style()
    show_home()

    win.mainloop()