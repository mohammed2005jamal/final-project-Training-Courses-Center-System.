import hashlib


class UserService:

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self, username, password, role):
        conn = DBConfig.connect()
        if conn is None:
            return False

        try:
            cursor = conn.cursor()
            sql = "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)"
            cursor.execute(sql, (username, self.hash_password(password), role))
            conn.commit()
            print("Registration successful!")
            return True
        except Exception as e:
            print("Registration Error:", e)
            return False
        finally:
            cursor.close()
            conn.close()