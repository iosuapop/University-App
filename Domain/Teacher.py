from typing import Dict, TypedDict

from Domain.Entity import Entity

class TeacherJSON(TypedDict):
    id: int
    name: str
    email: str
    department: str

class Teacher(Entity):
    """
    Teacher: the class that manipulate the Teacher in the university

    Atributes:

        name: name of the teacher = string
        email: email of the teacher = string
        department: department of the teacher = string
    """

    def __init__(self, id: int, name: str, email: str, department: str)-> None:
        """
        Constructor

        :param name: string
        :param email: string
        :param department: string
        """
        super().__init__(id)

        self.__name = name
        self.__email = email
        self.__department = department

    def get_name(self)-> str:
        """
        get_name: returns the name of the teacher
        :return: string
        """
        return self.__name

    def set_name(self, name: str)-> None:
        """
        set_name: sets the name of the teacher
        :param name: string
        :return: None
        """
        self.__name = name

    def get_email(self)-> str:
        """
        get_email: returns the email of the teacher
        :return: string
        """
        return self.__email

    def set_email(self, email: str)-> None:
        """
        set_email: sets the email of the teacher
        :param email: string
        :return: None
        """
        self.__email = email

    def get_department(self)-> str:
        """
        get_department: returns the department of the teacher
        :return: string
        """
        return self.__department

    def set_department(self, department: str)-> None:
        """
        set_department: sets the department of the teacher
        :param department: string
        :return: None
        """
        self.__department = department

    def __str__(self) -> str:
        """
        __str__: returns the string representation of the Teacher
        :return: string
        """
        return "{0} Teacher(Nume : {1}, Email : {2}, Department : {3})".format(
            super().__str__(), self.get_name(), self.get_email(), self.get_department()
        )

    def __eq__(self, other) -> bool:
        """
        __eq__: Compares two Teacher objects for equality based on their values
        :param other: Student
        :return: bool
        """
        if not isinstance(other, Teacher):
            return False
        return self.get_id() == other.get_id()

    def to_json(self) -> TeacherJSON:
        """
        to_json: Converts a Teacher object to the JSON (Dictionary)
        :return: TeacherJSON
        """
        return {
            "id":  self.get_id(),
            "name": self.get_name(),
            "email": self.get_email(),
            "department": self.get_department()
        }

    @staticmethod
    def from_json(json_data):
        """
        from_json: Converts a JSON (Dictionary) into a Teacher object
        :param json_data: TeacherJSON
        :return: Teacher
        """
        teacher = Teacher(
            int (json_data.get("id")),
            json_data.get("name"),
            json_data.get("email"),
            json_data.get("department"))

        return teacher