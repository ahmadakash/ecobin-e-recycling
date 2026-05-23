+--------------------------------------------------------+
|                      UI Layer                          |
|  (main.py, login.py, register.py, dashboard.py, ...)   |
+---------------------------+----------------------------+
                            |
                            | Calls Functions
                            v
+--------------------------------------------------------+
|                 Database Interface Layer               |
|                        (db.py)                         |
+---------------------------+----------------------------+
                            |
                            | SQL Queries via Connector
                            v
+--------------------------------------------------------+
|                    Database Layer                      |
|                   (MySQL: "ecobin")                    |
+--------------------------------------------------------+

1.  Front-End Interaction: The interface is built exclusively using Python's `tkinter` and `tkinter.ttk` (themed widgets). Standard utility functions handle dynamic window cleaning and UI rebuilding on the same root window canvas frame.
2.  Data Controller Layer (`db.py`): This script abstracts all standard SQL tasks. It intercepts inputs from the front-end forms, performs connection pooling protocols locally with safe parameterized queries (`%s`) preventing SQL injection risks, and pushes/pulls information safely.
3.  Persistence Store (MySQL): Holds tabular tracking state across sessions. When a request is created via the form, a natural initial status string constant (`pending`) is bound automatically by the backend engine until updated by administrators.

---

🛠 Prerequisites & Requirements

Ensure that your target deployment computer environment has the following software packages deployed:

* Python Runtime Engine: Python 3.8 to Python 3.12+ installed. (Verify with `python --version`).
* Operating System Graphing Framework: Standard Python builds include `tkinter` out of the box. *Linux users may occasionally need to install it manually using `sudo apt-get install python3-tk`*.
* Database Engine: MySQL Server 8.0 or equivalent instance (e.g., MariaDB) initialized locally.
* Python Dependencies: Python MySQL Interface Connector.

Install the absolute required Python package dependency using `pip`:
```bash
pip install mysql-connector-python

🗄 Database Installation & ConfigurationBefore running the graphical application interface, you must configure your MySQL instance structures.1. Database Setup ScriptLog into your MySQL Command Line Client or tool of choice (e.g., MySQL Workbench, phpMyAdmin) and execute the following commands to create the database schema:SQL-- Create the dedicated application schema
CREATE DATABASE IF NOT EXISTS ecobin;
USE ecobin;

-- 1. Create the Users table
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Create the Waste Requests table
CREATE TABLE IF NOT EXISTS waste_requests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    waste_type ENUM('Plastic', 'Paper', 'Metal', 'Electronic', 'Organic') NOT NULL,
    description TEXT,
    address TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);
2. Update Connection CredentialsOpen the db.py source script on your workstation and find the get_connection() method block. Modify the parameters to fit your server instance constraints:Pythondef get_connection():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",        # Replace with your MySQL username
            password="admin",    # Replace with your local MySQL password string
            database="ecobin"
        )
...


🗂 Application File CatalogAn overview of what every module does inside this project repository:File NameFunctional Scope Descriptionmain.pyThe Application Entry Point. Declares global system variables (color maps, fonts, runtime user cache states), instantiates the core OS root canvas, handles screen transition clears (switch_frame), and builds the sidebar interface wrapper.db.pyDatabase Communication Bridge. Manages pure SQL functions including connection setups, safe parameterized sign-up scripts (register_user), matching verification logic (login_user), and custom query transaction blocks.login.pyUser Login Interface Canvas. Generates the secure login interface card form. Collects user credentials, routes validation tasks to db.py, handles password masking, and triggers notifications on error.register.pyNew Account Creation Canvas. Standardized customer identity entry box fields. Collects full name, email strings, phone, and standard residency addresses to onboard new platform profiles.dashboard.pyInteractive Tracking Workspace. Provides users with a clear status report of past actions. Implements standard ttk.Treeview structural rows populated directly by user-specific primary keys retrieved on initialization.request_panel.pyNew Collection Request Form. Built-in operational drop-down selects matching official categories alongside textboxes tracking dynamic details to record pick-up items seamlessly.💻 Step-by-Step Execution GuideFollow these steps precisely to initialize the system cleanly from scratch:Clone or Organize Scripts: Group all 6 file scripts inside a single unique folder on your drive (e.g., EcoBin_App/). Ensure they are sitting side-by-side in the same root path.PlaintextEcoBin_App/
├── main.py
├── db.py
├── login.py
├── register.py
├── dashboard.py
└── request_panel.py
Start MySQL Instance: Turn on your database server engines and ensure the port paths are actively open.Run Application Launch Command: Navigate your console window terminal paths into that specific folder and call Python:Bashpython main.py