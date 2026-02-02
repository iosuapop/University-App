from typing import List, Dict, TypedDict
from copy import deepcopy

from Domain.Entity import Entity

class CourseJSON(TypedDict):
    id: int
    name: str
    credits: int
    listTeachers: Dict[str, List[int]]

class Course(Entity):
    """
    Course: the class that manipulate the Course in the university

    Attributes:
        empty_teachers: Dict[str, List[int]], static variable

        id: id of the course = int
        name: name of the course = string
        credits: credits of the course = string
        list_teachers: list of the teachers of the course = Dict[str, List[int]])={'professor': [], 'associate': [], 'lecturer' : [], 'assistant': []}
    """
    empty_teachers = {'professor': [], 'associate': [], 'lecturer' : [], 'assistant': []}

    def __init__(self,id: int, name: str, credits: int, list_teachers: Dict[str, List[int]]) -> None:
        """
        Constructor

        :param id: entity of the course = int
        :param name: string
        :param credits: int
        :param list_teachers: Dict[str, List[int]]

        :raise: ValueError if credits are negative or zero

        :return: None
        """
        super().__init__(id)

        self.__name = name

        if credits <= 0:
            raise ValueError("Credits cannot be negative or zero")
        else:
            self.__credits = credits

        self.__list_teachers = deepcopy(list_teachers)

    def get_name(self) -> str:
        """
        get_name: returns the name of the course
        :return: string
        """
        return self.__name

    def set_name(self, name: str) -> None:
        """
        set_name: sets the name of the course
        :param name: string
        :return: None
        """
        self.__name = name

    def get_credits(self) -> int:
        """
        get_credits: returns the credits of the course
        :return: int
        """
        return self.__credits

    def set_credits(self, credits: int) -> None:
        """
        set_credits: sets the credits of the course
        :param credits: int

        :raise: ValueError if credits are negative or zero

        :return: None
        """
        if credits <= 0:
            raise ValueError("Credits cannot be negative or zero")
        else:
            self.__credits = credits

    def get_list_teachers(self) -> Dict[str, List[int]]:
        """
        get_list_teachers: returns the list of the teachers of the course
        :return: Dict[str, List[int]]
        """
        return deepcopy(self.__list_teachers)

    def set_list_teachers(self, list_teachers: Dict[str, List[int]]) -> None:
        """
        set_list_teachers: sets the list of the teachers of the course
        :param list_teachers: Dict[str, List[int]]
        :return: None
        """
        self.__list_teachers = deepcopy(list_teachers)

    def __eq__(self, other) -> bool:
        """
        __eq__: Compares two Course objects for equality based on their values
        :param other: Course
        :return: bool
        """
        if not isinstance(other, Course):
            return False
        return self.get_id() == other.get_id()

    def __str__(self) -> str:
        """
        __str__: returns the string representation of the Course
        :return: string
        """
        return "{0} Course(Name : {1}, credits : {2}, listTeachers : {3})".format(
            super().__str__(), self.get_name(), self.get_credits(), self.get_list_teachers()
        )

    def to_json(self) -> CourseJSON:
        """
        to_json: Converts a Course object to the JSON (Dictionary)
        :return: CourseJSON
        """
        return {
            "id":  self.get_id(),
            "name": self.get_name(),
            "credits": self.get_credits(),
            "listTeachers": self.get_list_teachers()
        }

    @staticmethod
    def from_json(json_data):
        """
        from_json: Converts a JSON (Dictionary) into a Course object
        :param json_data: CourseJSON
        :return: Course
        """
        course = Course(
            int (json_data.get("id")),
            json_data.get("name"),
            int (json_data.get("credits")),
            json_data.get("listTeachers"))

        return course