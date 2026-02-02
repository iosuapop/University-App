from typing import TypedDict

from Domain.Entity import Entity

class EnrollmentJSON(TypedDict):
    id: int
    id_student: int
    id_course: int

class Enrollment(Entity):
    """
    Enrollment: the class that manipulate the Enrollment in the university
    A student applies to a course by enrolling himself

    Attributes:

        :param id: entity of the enrollment = int
        id_student: id of the student that is enrolling = int
        id_course: id of the course that is enrolling to = int
    """

    def __init__(self, id: int, id_student: int, id_course: int) -> None:
        """
        Constructor

        :param id_student: int
        :param id_course: int

        :return: None
        """
        super().__init__(id)

        self.__id_student = id_student
        self.__id_course = id_course

    def get_id_student(self) -> int:
        """
        get_id_student: return the id of the student that is enrolled
        :return: int
        """
        return self.__id_student

    def set_id_student(self, id_student: int) -> None:
        """
        set_id_student: set the id of the student that is enrolled
        :param id_student: int
        :return: None
        """
        self.__id_student = id_student

    def get_id_course(self) -> int:
        """
        get_id_course: return the id of the course that is enrolled to
        :return: int
        """
        return self.__id_course

    def set_id_course(self, id_course: int) -> None:
        """
        set_id_course: set the id of the course that is enrolled to
        :param id_course: int
        :return: None
        """
        self.__id_course = id_course


    def __str__(self) -> str:
        """
        __str__: return the string representation of the Enrollment
        :return: string
        """
        return "{0} Entrollment(IdStudent : {1}, IdCourse : {2})".format(
            super().__str__(), self.get_id_student(), self.get_id_course()
        )

    def __eq__(self, other) -> bool:
        """
        __eq__: Compares two Enrollment objects for equality based on their values
        :param other: Enrollment
        :return: bool
        """
        if not isinstance(other, Enrollment):
            return False
        return self.get_id() == other.get_id()

    def to_json(self) -> EnrollmentJSON:
        """
        to_json: Converts an Enrollment object to the JSON (Dictionary)
        :return: EnrollmentJSON
        """
        return {
            "id":  self.get_id(),
            "id_student": self.get_id_student(),
            "id_course": self.get_id_course()
        }

    @staticmethod
    def from_json(json_data):
        """
        from_json: Converts a JSON (Dictionary) to an Enrollment object
        :param json_data: EnrollmentJSON
        :return: Enrollment
        """
        enrollment = Enrollment(
            int (json_data.get("id")),
            int (json_data.get("id_student")),
            int (json_data.get("id_course"))
        )

        return enrollment
