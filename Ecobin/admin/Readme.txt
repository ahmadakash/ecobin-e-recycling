EcoBin - Smart Waste Management Admin Panel 👑EcoBin Admin Panel is a comprehensive desktop management dashboard built with Python (Tkinter) and MySQL. It serves as the administrative central command for the EcoBin ecosystem, allowing system supervisors to oversee registered users, monitor active waste collectors (recyclers), review user-submitted disposal requests, appoint new field personnel, and analyze completed recycling performance reports via deep visual data logs.📋 Table of ContentsKey FeaturesSystem Architecture & WorkflowPrerequisites & RequirementsDatabase Schema SetupApplication File CatalogStep-by-Step Installation & LaunchUser Guide (How It Works)Support & Troubleshooting🚀 Key FeaturesSecure Administrative Gate: Restricted backend entry requiring structural email and password validation from a dedicated admins verification table.Modular Multi-Pane Dashboard: A robust master sidebar layout utilizing dynamic canvas refreshing to swap operational modules within a single desktop workspace window.User & Personnel Auditing: Dedicated, scrollable analytical data grids (ttk.Treeview) providing immediate access to citizen records and recycler employee statuses.Waste Request Command: Provides supervisors with systemic oversight over all open requests, featuring the administrative capability to delete entries directly via the UI.Personnel Onboarding (Appoint Engine): Interactive graphical form validation to register and instantly provision new field recycler accounts into the relational database.Performance Metric Reporting: Advanced multi-table relational join configurations generating a live ledger tracking exactly how many collection tasks each individual recycler has completed.🏗 System Architecture & WorkflowThe architecture utilizes an entry-bootstrapped design structure where views map structural frame containers up to centralized controllers:    
    +--------------------------------------------------------+
    |                     Admin UI Frame                     |
    |      (main.py -> login.py -> dashboard.py Canvas)      |
    +---------------------------+----------------------------+
                                |
                  Selects Tab / Submits Form
                                v
    +--------------------------------------------------------+
    |         Sub-Module Layout Engines & UI Forms           |
    | (user.py, recycler.py, request.py, appoint.py, ...)    |
    +---------------------------+----------------------------+
                                |
                   Invokes SQL Connection
                                v
    +--------------------------------------------------------+
    |             Database Connectivity Layer                |
    |                       (db.py)                          |
    +---------------------------+----------------------------+
                                |
                      TCP Connection Socket
                                v
    +--------------------------------------------------------+
    |               MySQL Secure Database Server             |
    |                    (Schema: "ecobin")                  |
    +--------------------------------------------------------+
The Context Switcher Pattern: Rather than spawning messy floating sub-windows, clicking a sidebar category triggers clear_frame(), purging active child elements before immediately instantiating the newly targeted module layout inside the persistent layout workspace.Abstracted SQL Pipeline: Sub-modules never hardcode manual raw socket protocols; they call functional interfaces via db.py to securely pipe inputs, prevent application freezing, and capture exceptions cleanly.🛠 Prerequisites & RequirementsBefore setting up the control panel, ensure that your environment has the following prerequisites configured:Python Runtime: Python 3.8 to 3.12+ installed. (Verify using python --version).Visual GUI Framework: Tkinter and its themed extensions (ttk) come bundled with base installs on Windows/macOS. Linux environments may require explicit packages: sudo apt install python3-tk.Database Management System: A configured MySQL Server instance (8.0 or newer).Python Database Driver: Standard relational connection driver for safe query pipelines.Install the essential library connection module using your terminal:Bashpip install mysql-connector-python
🗄 Database Schema SetupThis admin system expects an operational schema environment featuring five interconnected tables (users, recyclers, waste_requests, admins). Open your preferred query engine (such as MySQL Workbench) and execute the complete deployment script below:SQL-- Establish core operational schema
CREATE DATABASE IF NOT EXISTS ecobin;
USE ecobin;

-- 1. Main Citizen Profile Database
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address TEXT NOT NULL
);

-- 2. Recycler Employee Profile Database
CREATE TABLE IF NOT EXISTS recyclers (
    recycler_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    status ENUM('active', 'inactive') DEFAULT 'active'
);

-- 3. Waste Pick-up Transaction Logging Database
CREATE TABLE IF NOT EXISTS waste_requests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    recycler_id INT DEFAULT NULL,
    waste_type ENUM('Plastic', 'Paper', 'Metal', 'Electronic', 'Organic') NOT NULL,
    description TEXT,
    address TEXT NOT NULL,
    status ENUM('pending', 'assigned', 'collected') DEFAULT 'pending',
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (recycler_id) REFERENCES recyclers(recycler_id) ON DELETE SET NULL
);

-- 4. Secure Admin Credentials Database
CREATE TABLE IF NOT EXISTS admins (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

-- MANDATORY INSERTS: Feed initial configuration data to allow platform login
INSERT INTO admins (email, password) VALUES ('admin@ecobin.com', 'admin123');

-- OPTIONAL TESTING DATA: Populates data layers for immediate grid view validation
INSERT INTO users (full_name, email, password, phone, address) 
VALUES ('Jane Smith', 'jane@example.com', 'user123', '555-0192', '123 Green St');

INSERT INTO recyclers (full_name, email, password, phone, status) 
VALUES ('Alex Green', 'alex@ecobin.com', 'rec123', '555-0431', 'active');

INSERT INTO waste_requests (user_id, recycler_id, waste_type, description, address, status)
VALUES (1, 1, 'Electronic', 'Old Computer Monitor and wires', '123 Green St', 'collected');
⚠️ Critical Verification Note: Ensure that the database parameters (host="localhost", user="root", password="admin") inside the connect_db() method of db.py match your local MySQL configuration string parameters exactly.🗂 Application File CatalogTarget Script File NameArchitectural Responsibility Matrixmain.pySystem Entry Bootstrapper. Initializes the master thread and handles the primary software launch sequence.db.pyRelational Data Connector. Dedicated connector library file standardizing transactional routines targeting the underlying MySQL daemon.login.pyGatekeeper Authentication Form. Renders the administrative entry layout card, parsing safe input credentials directly against the backend tables.dashboard.pyMaster Frame Controller. Instantiates the layout frame window, controls theme styles, and handles left sidebar selection requests.user.pyCitizen Information Ledger. Handles multi-column grid layouts rendering data models tracking registered local user records.recycler.pyField Operator Audit Grid. Displays detailed structural metrics on your active field workers along with live operational account statuses.request.pyDisposal Matrix Monitor. Tracks all scheduled requests and maps system delete triggers to manage system logs safely.appoint.pyRecycler Provisioning System. Provides a secure administrative registration utility card to onboard new collectors to the operations pool.complete.pyAnalytics & Aggregation Engine. Executes multi-table relational join aggregation queries to summarize operational metrics per recycler employee.💻 Step-by-Step Installation & LaunchFollow these exact steps to launch the application interface:Consolidate Project Structure: Place all 9 code modules side-by-side inside an isolated directory folder path (e.g., EcoBin_Admin/).PlaintextEcoBin_Admin/
├── main.py
├── login.py
├── dashboard.py
├── db.py
├── user.py
├── recycler.py
├── request.py
├── appoint.py
└── complete.py
Start Your Database: Verify that your MySQL server is running and ensure that the Database Schema Setup has been deployed.Execute Launch Terminal Command: Open your command line console interface, navigate to your root project folder path, and run:Bashpython main.py