Key FeaturesSecure Authentication Management: Restricts panel entry using email validation criteria linked to a custom recyclers status verification tracking routine.Central Operations Sidebar: Provides a dark sidebar enabling single-click navigation transitions across your workflow modules.Live Task Overview Table: Renders active collections dynamically via stylized desktop grids (ttk.Treeview) capturing primary identification markers, customer contact metrics, address lines, and specific waste classifications.Contextual Data Details Panel: Implements state binders allowing click-focused selection highlights to display verbose textual details for any targeted entry.Historical Audit Trails: Saves an persistent timeline logging historic collection timestamps and performance details completed by the logged-in agent.🏗 System Architecture & WorkflowThe platform handles secure data transactions via an event-driven architecture using Python's GUI canvas loop layers:    +--------------------------------------------------------+
    |                      UI Canvas                         |
    |    (main.py -> login.py -> dashboard.py panels)        |
    +---------------------------+----------------------------+
                                |
                                | SQL Execution
                                v
    +--------------------------------------------------------+
    |               Database Communications                  |
    |                      (db.py)                           |
    +---------------------------+----------------------------+
                                |
                                | Parameterized TCP Socket
                                v
    +--------------------------------------------------------+
    |                  MySQL Persistence Store               |
    |                   (Schema: "ecobin")                   |
    +--------------------------------------------------------+
Authentication Gate: Launch scripts forward to login.py. Only users with an 'active' status profile inside the relational tables are generated an identity token to access the operations console.Dynamic Canvas Purging: The script features standard element clearing routines (winfo_children().destroy()), allowing a single master native execution window to mutate screens dynamically without leaking background operating overhead.Transactional Mutations: When an entry is toggled as resolved via the visual buttons, the application issues transaction updates (UPDATE waste_requests) binding the worker tracking token with timestamps generated directly by the underlying server clock (NOW()).🛠 Prerequisites & RequirementsBefore deploying, ensure your machine platform features these packages:Python Runtime Environment: Python 3.8 to 3.12+ installed. (Verify with python --version).Visual Graphics System: The tkinter library comes bundled with base installs for Windows and macOS. Linux platforms may require explicit dependency calls via sudo apt install python3-tk.Relational Database Server: MySQL Server instance 8.0+ or equivalent (e.g., MariaDB).Network Driver Interface: Python MySQL driver connector.Execute this package controller terminal command inside your workspace directory to install dependencies:Bashpip install mysql-connector-python
🗄 Database Schema SetupYour application interfaces speak with tables named users, recyclers, and waste_requests. Log into your preferred engine interface (such as MySQL Workbench) and run the initialization logic below:SQL-- Create the main system workspace
CREATE DATABASE IF NOT EXISTS ecobin;
USE ecobin;

-- 1. Master Customer Identity Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address TEXT NOT NULL
);

-- 2. Recycler Staff Identity Table
CREATE TABLE IF NOT EXISTS recyclers (
    recycler_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    status ENUM('active', 'inactive') DEFAULT 'active'
);

-- 3. Operational Transactions Collection Table
CREATE TABLE IF NOT EXISTS waste_requests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    recycler_id INT DEFAULT NULL,
    waste_type ENUM('Plastic', 'Paper', 'Metal', 'Electronic', 'Organic') NOT NULL,
    description TEXT,
    address TEXT NOT NULL,
    status ENUM('pending', 'assigned', 'collected') DEFAULT 'pending',
    collected_date DATETIME DEFAULT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (recycler_id) REFERENCES recyclers(recycler_id) ON DELETE SET NULL
);

-- OPTIONAL: Insert a default test recycler account to enable immediate testing login
INSERT INTO recyclers (full_name, email, password, status) 
VALUES ('John Doe', 'recycler@ecobin.com', 'admin123', 'active');
⚙️ Connection Parameters Check: If your local database host password parameters differ from the defaults (user="root", password="admin"), adapt those strings inside the connection method block found in db.py.🗂 Application File CatalogTarget Script File NameArchitectural Responsibility Matrixmain.pyBootstrap Entry Node. Serves as the default execution target, loading initialization logic wrappers to boot the main frame window.db.pyPersistence Driver Connection. Standardizes core connection mapping logic to communicate securely with the local MySQL server daemon.login.pyAuthentication Form Interface. Captures access credentials, evaluates active status markers via database logic, and handles user login verification.dashboard.pyOperational Command Hub. Builds the system sidebar frame workspace and manages core state visualization tools, list tracking grids, detail lookups, and task markers.complete.pyHistorical Analytics Ledger. Queries historical records via localized table scripts to render lists of items successfully retrieved by an individual agent.request_panel.pyCustomer Request Mock View. An independent user client subsystem used to log drop-down category requests, localized text descriptions, and pickup addresses into collection table lines.register.pyCustomer Account Signup Module. Independent registration engine module intended for end-user signup processing, feeding information arrays straight down to your persistence structures.💻 Step-by-Step Installation & LaunchVerify Asset Grouping: Ensure that all 7 code module assets sit cleanly alongside each other within a singular shared folder block path directory.Start SQL Server Daemon: Open your command configuration terminal, boot up the MySQL database instance, and confirm the database schemas are deployed.Execute Main Application: Open your system command console path directly within the source folder path and run the system command:Bashpython main.py