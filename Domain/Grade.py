import datetime
from typing import TypedDict

from Domain.Entity import Entity

class GradeJSON(TypedDict):
    id: int
    id_enrollment: int
    grade: int
    date: str

class Grade(Entity):
    """
    Grade: the class that manipulate the Grade in the university
    A grade is associated to an enrollment that has a student and a course

    Attributes:

        id: id of the course = int
        id_enrollment: id of the enrollment that we assign the grade to = int
        grade: grade, a number between 1 and 10 = int
        date: date of reciving grade = datetime.date
    """

    def __init__(self, id: int, id_enrollment: int, grade: int, date: datetime.date) -> None:
        """
        Constructor

        :param id: entity of the grade = int
        :param id_enrollment: int
        :param grade: int
        :param date: datetime.date

        :raises ValueError: if grade is not between 1 and 10

        :return: None
        """
        super().__init__(id)

        self.__id_enrollment = id_enrollment

        if grade < 1 or grade > 10:
            raise ValueError("Grade must be between 1 and 10")
        else:
            self.__grade = grade

        self.__date = date

    def get_id_enrollment(self) -> int:
        """
        get_id_enrollment: return the id of the enrollment
        :return: int
        """
        return self.__id_enrollment

    def set_id_enrollment(self, id_enrollment: int) -> None:
        """
        set_id_enrollment: set the id of the enrollment
        :param id_enrollment: int
        :return: None
        """
        self.__id_enrollment = id_enrollment

    def get_grade(self) -> int:
        """
        get_grade: return the grade of the enrollment
        :return: int
        """
        return self.__grade

    def set_grade(self, grade: int) -> None:
        """
        set_grade: set the grade of the enrollment
        :param grade: int

        :raises ValueError: if grade is not between 1 and 10

        :return: None
        """
        if grade < 1 or grade > 10:
            raise ValueError("Grade must be between 1 and 10")
        else:
            self.__grade = grade

    def get_date(self) -> datetime.date:
        """
        get_date: return the date of reciving grade
        :return: datetime.date
        """
        return self.__date

    def set_date(self, date: datetime.date) -> None:
        """
        set_date: set the date of reciving grade

        :param date: datetime.date
        :return: None
        """
        self.__date = date

    def __str__(self) -> str:
        """
        __str__: returns the string representation of the Grade
        :return: string
        """
        return "{0} Grade(IdEnrollment : {1}, Grade : {2}, Date : {3})".format(
            super().__str__(), self.get_id_enrollment(), self.get_grade(), str (self.get_date())
        )

    def __eq__(self, other) -> bool:
        """
        __eq__: Compares two Grade objects for equality based on their ids
        :param other: Grade
        :return: bool
        """
        if not isinstance(other, Grade):
            return False
        return self.get_id() == other.get_id()

    def to_json(self) -> GradeJSON:
        """
        to_json: Converts a Grade object to the JSON (Dictionary)
        :return: GradeJSON
        """
        return {
            "id":  self.get_id(),
            "id_enrollment": self.get_id_enrollment(),
            "grade": self.get_grade(),
            "date": str(self.get_date().strftime("%d-%m-%Y"))
        }

    @staticmethod
    def from_json(json_data):
        """
        from_json: Converts a JSON (Dictionary) into a Grade object
        :param json_data: GradeJSON
        :return: Grade
        """
        date = datetime.datetime.strptime(json_data.get("date"), "%d-%m-%Y").date()

        grade = Grade(
            int (json_data.get("id")),
            json_data.get("id_enrollment"),
            json_data.get("grade"),
            date
        )

        return grade