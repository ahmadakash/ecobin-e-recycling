import mysql.connector
from tkinter import messagebox

def get_connection():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin", # Replace with your MySQL password
            database="ecobin"
        )
    except mysql.connector.Error as err:
        messagebox.showerror("DB Error", f"Connection Failed: {err}")
        return None

def register_user(name, email, password, phone, address):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = """INSERT INTO users (full_name, email, password, phone, address) 
                   VALUES (%s, %s, %s, %s, %s)"""
        try:
            cursor.execute(query, (name, email, password, phone, address))
            conn.commit()
            return True
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Registration Failed: {err}")
            return False
        finally:
            conn.close()
    return False

def login_user(email, password):
    conn = get_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        cursor.execute(query, (email, password))
        user = cursor.fetchone()
        conn.close()
        return user
    return None

def insert_request(user_id, waste_type, description, address):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = """INSERT INTO waste_requests (user_id, waste_type, description, address, status) 
                   VALUES (%s, %s, %s, %s, 'pending')"""
        try:
            cursor.execute(query, (user_id, waste_type, description, address))
            conn.commit()
            return True
        finally:
            conn.close()
    return False

def get_user_history(user_id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = "SELECT request_id, waste_type, status, request_date FROM waste_requests WHERE user_id = %s"
        cursor.execute(query, (user_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows
    return []