
import mysql.connector

def connect_database():
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_MYSQL_PASSWORD",
            database="banking_management"
        )

        if con.is_connected():
            print("NEXUS BANK DATABASE CONNECTED!")
            return con

    except mysql.connector.Error as e:
        print("Database Error:", e)

    return None

