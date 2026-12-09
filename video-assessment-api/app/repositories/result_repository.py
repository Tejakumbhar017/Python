import mysql.connector
from app.models.result import Result


class ResultRepository:

    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="pass",
            database="tflcomentor"
        )

    def create_result(self, result: Result):

        cursor = self.connection.cursor()

        try:
            query = """
                INSERT INTO assessment_results
                (student_id, total_score, result_title, mentor_feedback)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                result.student_id,
                result.total_score,
                result.result_title,
                result.mentor_feedback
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

    def get_all_results(self):

        cursor = self.connection.cursor(dictionary=True)

        try:
            query = "SELECT * FROM assessment_results"

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            raise e

        finally:
            cursor.close()
            self.connection.close()