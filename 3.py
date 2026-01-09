
class CoursesDisplay:

    def show_all_courses(self):
        conn = DBConfig.connect()
        if conn is None:
            return

        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM courses")
            courses = cursor.fetchall()

            print("Available Courses:")
            for course in courses:
                name = course.get("courseName")        # أو "course_name" حسب جدولك
                desc = course.get("description")       # تأكد من اسم العمود
                print(f"- {name} : {desc}")

        except Exception as e:
            print("Error fetching courses:", e)
        finally:
            cursor.close()
            conn.close()
