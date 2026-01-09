import mysql.connector

class DBConfig:
    @staticmethod
    def connect():
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",      # ضع كلمة مرور MySQL إن وجدت
                database="university_db"
            )
            return conn
        except mysql.connector.Error as e:
            print("Connection failed:", e)
            return None