import mysql.connector
from app.models.assessment_score import AssessmentScore


class AssessmentScoreRepository:

    def __init__(self):
        self.connection = mysql.connector.connect( host="localhost", user="root",password="pass", database="tflcomentor")

    def create_score(self, assessment_score: AssessmentScore):

        cursor = self.connection.cursor()

        try:
            query = """
                INSERT INTO student_assessment_scores
                (student_id, rubric_id, score)
                VALUES (%s, %s, %s)
            """

            values = (
                assessment_score.student_id,
                assessment_score.rubric_id,
                assessment_score.score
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

    def get_all_scores(self):

        cursor = self.connection.cursor(dictionary=True)

        try:
            query = "SELECT * FROM student_assessment_scores"

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            raise e

        finally:
            cursor.close()
            self.connection.close()