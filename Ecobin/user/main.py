import tkinter as tk # GUI LIBRARY
import login        # LOGIN UI
import register      # REGISTER UI
import dashboard    # DASHBOARD UI
import request_panel # REQUEST FORM UI


# COLOR PALETTE 
COLORS = {
    "primary": "#355872",
    "secondary": "#7AAACE",
    "accent": "#9CD5FF",
    "background": "#F7F8F0",
    "white": "#FFFFFF",
    "text_dark": "#2F3640"
}

FONTS = {
    "h1": ("Segoe UI", 24, "bold"),
    "h2": ("Segoe UI", 18, "bold"),
    "body": ("Segoe UI", 11)
}

current_user = None

# UTILITY TO CLEAR FRAME
def switch_frame(root):
    for widget in root.winfo_children():
        widget.destroy()


# AUTH CALLBACK 
def auth_done(root, user_data):
    global current_user
    current_user = user_data
    show_app(root)


# LOGIN
def show_login(root):
    switch_frame(root)
    login.load_login_ui(root,lambda data: auth_done(root, data),lambda: show_reg(root),COLORS,FONTS)


# REGISTER 
def show_reg(root):
    switch_frame(root)
    register.load_register_ui(
        root,
        lambda: show_login(root),
        COLORS,
        FONTS
    )


# WELCOME SCREEN 
def show_welcome(content, root):
    switch_frame(content)

    frame = tk.Frame(content, bg=COLORS["background"])
    frame.pack(expand=True)

    tk.Label(
        frame,
        text="Welcome to EcoBin",
        font=("Segoe UI", 26, "bold"),
        bg=COLORS["background"],
        fg=COLORS["primary"]
    ).pack(pady=(40, 10))

    tk.Label(
        frame,
        text="Give your recycling waste a valuable second life 🌱",
        font=("Segoe UI", 12),
        bg=COLORS["background"],
        fg=COLORS["secondary"]
    ).pack(pady=(0, 30))

    box = tk.Frame(frame, bg=COLORS["accent"], padx=30, pady=30)
    box.pack(padx=50)

    tk.Label(
        box,
        text="♻ Why EcoBin?",
        font=("Segoe UI", 14, "bold"),
        bg=COLORS["accent"],
        fg=COLORS["primary"]
    ).pack(pady=(0, 10))

    tk.Label(
        box,
        text=(
            "• Turn waste into valuable resources\n"
            "• Keep environment clean\n"
            "• Easy waste request system\n"
            "• Fast recycler response\n\n"
            "Together we build a greener future 🌍"
        ),
        font=("Segoe UI", 11),
        bg=COLORS["accent"],
        fg=COLORS["primary"],
        justify="left"
    ).pack()

    tk.Button(
        frame,
        text="Go to Dashboard",
        bg=COLORS["primary"],
        fg=COLORS["background"],
        font=FONTS["body"],
        padx=25,
        pady=10,
        command=lambda: dashboard.load_dashboard(
            content,
            current_user['user_id'],
            COLORS,
            FONTS
        )
    ).pack(pady=25)


# MAIN APP
def show_app(root):
    switch_frame(root)

    # SIDEBAR 
    sidebar = tk.Frame(root, width=260, bg=COLORS["primary"])
    sidebar.pack(side="left", fill="y")

    tk.Label(
        sidebar,
        text="EcoBin",
        font=FONTS["h1"],
        bg=COLORS["primary"],
        fg=COLORS["background"]
    ).pack(pady=(40, 5))

    tk.Label(
        sidebar,
        text="Smart Waste System",
        font=FONTS["body"],
        bg=COLORS["primary"],
        fg=COLORS["accent"]
    ).pack(pady=(0, 30))

    # CONTENT 
    content = tk.Frame(root, bg=COLORS["background"])
    content.pack(side="right", fill="both", expand=True)

    #  NAVIGATION 
    tk.Button(
        sidebar,
        text="📊 Dashboard",
        bg=COLORS["secondary"],
        fg=COLORS["text_dark"],
        font=FONTS["body"],
        bd=0,
        command=lambda: dashboard.load_dashboard(
            content,
            current_user['user_id'],
            COLORS,
            FONTS
        )
    ).pack(fill="x", pady=10, padx=15)

    tk.Button(
        sidebar,
        text="➕ New Request",
        bg=COLORS["secondary"],
        fg=COLORS["text_dark"],
        font=FONTS["body"],
        bd=0,
        command=lambda: request_panel.load_request_form(
            content,
            current_user['user_id'],
            COLORS,
            FONTS,
            lambda: dashboard.load_dashboard(
                content,
                current_user['user_id'],
                COLORS,
                FONTS
            )
        )
    ).pack(fill="x", pady=10, padx=15)

    tk.Button(sidebar,
        text="🚪 Logout",
        bg=COLORS["accent"],
        fg=COLORS["text_dark"],
        font=FONTS["body"],
        bd=0,
        command=lambda: show_login(root)
    ).pack(side="bottom", fill="x", pady=20, padx=15)

    
    # SHOW WELCOME FIRST (NOT DASHBOARD)
    show_welcome(content, root)


#RUN APP
if __name__ == "__main__":
    root = tk.Tk()
    root.title("EcoBin - Smart Waste System")
    root.geometry("1050x720")
    root.configure(bg=COLORS["background"])

    show_login(root)
    root.mainloop()