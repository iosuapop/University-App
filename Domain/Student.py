from typing import TypedDict

from Domain.Entity import Entity

class StudentJSON(TypedDict):
    id: int
    name: str
    email: str
    year_of_study: int
    field: str

class Student(Entity):
    """
    Student: the class that manipulate the Student in the university

    Atributes:

        name: name of the student = string
        email: email of the student = string
        year_of_study: year of the student = int
        field: field of the student = string
    """

    def __init__(self, id: int, name: str, email: str, year_of_study: int, field: str) -> None:
        """
        Constructor

        :param name: string
        :param email: string
        :param year_of_study: int
        :param field: string

        :raise ValueError: raised if year_of_study is not between 1 and 6

        :return: None
        """
        super().__init__(id)
        self.__name = name
        self.__email = email

        if year_of_study < 1 or year_of_study > 6:
            raise ValueError("Year of study must be between 1 and 6")
        else:
            self.__year_of_study = year_of_study
        self.__field = field

    def get_name(self) -> str:
        """
        get_name: gets the name of the student
        :return: string
        """
        return self.__name

    def set_name(self, name: str) -> None:
        """
        set_name: sets the name of the student
        :param name: string
        :return: None
        """
        self.__name = name

    def get_email(self) -> str:
        """
        get_email: gets the email of the student
        :return: string
        """
        return self.__email

    def set_email(self, email: str) -> None:
        """
        set_email: sets the email of the student
        :param email: string
        :return: None
        """
        self.__email = email

    def get_year_of_study(self) -> int:
        """
        get_year_of_study: gets the year of the study
        :return: int
        """
        return self.__year_of_study

    def set_year_of_study(self, year_of_study: int) -> None:
        """
        set_year_of_study: sets the year of the study
        :param year_of_study: int

        :raise ValueError: raised if year_of_study is not between 1 and 6

        :return: None
        """
        if year_of_study < 1 or year_of_study > 6:
            raise ValueError("Year of study must be between 1 and 6")
        else:
            self.__year_of_study = year_of_study

    def get_field(self) -> str:
        """
        get_field: gets the field of the student
        :return: string
        """
        return self.__field

    def set_field(self, field: str) -> None:
        """
        set_field: sets the field of the student
        :param field: string
        :return: None
        """
        self.__field = field

    def __str__(self):
        """
        __str__: gets the string representation of the Student
        :return: string
        """
        return "{0} Student(Nume : {1}, Email : {2}, YearOfStudy : {3}, Field : {4})".format(
            super().__str__(), self.get_name(), self.get_email(), self.get_year_of_study(), self.get_field()
        )

    def __eq__(self, other) -> bool:
        """
        __eq__: Compares two Student objects for equality based on their values
        :param other: Student
        :return: bool
        """
        if not isinstance(other, Student):
            return False
        return self.get_id() == other.get_id()

    def to_json(self) -> StudentJSON:
        """
        to_json: Converts a Student object to the JSON (Dictionary)
        :return: StudentJSON
        """
        return {
            "id":  self.get_id(),
            "name": self.get_name(),
            "email": self.get_email(),
            "year_of_study": self.get_year_of_study(),
            "field": self.get_field()
        }

    @staticmethod
    def from_json(json_data):
        """
        from_json: Converts a JSON (Dictionary) into a Student object
        :param json_data: StudentJSON
        :return: Student
        """
        Student.idStudent = Student.idStudent - 1
        student = Student(
            int(json_data.get("id")),
            json_data.get("name"),
            json_data.get("email"),
            int (json_data.get("year_of_study")),
            json_data.get("field"))

        return student