import mysql.connector
from app.models.rubric import Rubric


class RubricRepository:

    def __init__(self):
        self.connection = mysql.connector.connect(host="localhost",user="root",password="pass",database="tflcomentor")

    def create_rubric(self, rubric: Rubric):

        cursor = self.connection.cursor()

        try:
            query = """
                INSERT INTO assessment_rubric
                (
                    student_id,depth_of_understanding, practical_demonstration,problem_solving_ability,content_composition,  storytelling_ability,
                    communication_skills,
                    presentation_and_confidence,
                    visual_and_video_quality,
                    ai_literacy_and_independent_thinking,
                    professionalism_and_audience_engagement,
                    max_marks
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                rubric.student_id,
                rubric.depth_of_understanding,
                rubric.practical_demonstration,
                rubric.problem_solving_ability,
                rubric.content_composition,
                rubric.storytelling_ability,
                rubric.communication_skills,
                rubric.presentation_and_confidence,
                rubric.visual_and_video_quality,
                rubric.ai_literacy_and_independent_thinking,
                rubric.professionalism_and_audience_engagement,
                rubric.max_marks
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

    def get_all_rubrics(self):

        cursor = self.connection.cursor(dictionary=True)

        try:
            query = "SELECT * FROM assessment_rubric"

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            raise e

        finally:
            cursor.close()
            self.connection.close()