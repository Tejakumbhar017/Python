import mysql.connector
from app.models.student import Student


class StudentRepository:

    def __init__(self):
        self.connection = mysql.connector.connect(host="localhost",user="root",password="pass",database="tflcomentor")

    def create_student(self, student: Student):

        cursor = self.connection.cursor()

        try:
            query = """
                INSERT INTO student_info
                (student_name, topic, evaluate_mentor, assessment_date)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                student.student_name,
                student.topic,
                student.evaluate_mentor,
                student.assessment_date
            )

            cursor.execute(query, values)
            self.connection.commit()

            return cursor.lastrowid

        except Exception as e:
            self.connection.rollback()
            raise e

        finally:
            cursor.close()
            self.connection.close()

    def get_all_students(self):

        cursor = self.connection.cursor(dictionary=True)

        try:
            query = "SELECT * FROM student_info"

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            raise e

        finally:
            cursor.close()
            self.connection.close()