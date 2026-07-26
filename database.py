import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Manv@1234",   # Replace with your MySQL password
        database="hal_project"
    )
    return conn