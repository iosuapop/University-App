from typing import List

from Domain.Grade import Grade
from Utils.OperationsJSON import OperationsJSON


class RepoGrades:
    """
    RepoGrades: the class responsible for storing grades in memory and in json file

    Attributes:
        filename: file name where to store and load the grades to/from json = string
        courses: list of Grades in memory = List[Grade]
    """
    def __init__(self, filename: str) -> None:
        """
        Constructor

        :param filename: string
        :return: None
        """
        self.__grades: List[Grade] = []
        # self.loadRepo()
        self.__filename = filename

    def add_grade(self, grade: Grade) -> None:
        """
        add_grade: adds a grade to the grades list

        :param grade: Grade

        :raises Exception: if grade already exists

        :return: None
        """
        if grade not in self.__grades:
            self.__grades.append(grade)
        else:
            raise Exception("Grade already exists")

    def get_grades(self) -> List[Grade]:
        """
        get_grades: returns the grades list

        :return: List[Grade]
        """
        return list(self.__grades)

    def find_grade(self, grade_id: int) -> Grade:
        """
        find_grade: finds the grade by id

        :param grade_id: int

        :exception : if the grade with the given id is not found raise exception

        :return: Grade
        """
        for grade in self.__grades:
            if grade.get_id() == grade_id:
                return grade
        raise Exception(f"Grade not found")

    def remove_grade(self, grade_id: int) -> None:
        """
        remove_grade: removes the grade by id

        :param grade_id: int

        :raises Exception: if grade not found

        :return: None
        """
        grade = self.find_grade(grade_id)
        self.__grades.remove(grade)

    def modify_grade(self, grade_id: int, grade: Grade) -> None:
        """
        modify_grade: modify the grade by id

        :param grade_id: int
        :param grade: Grade
        :return: None
        """
        new_grade = Grade(grade_id, grade.get_id_enrollment(), grade.get_grade(), grade.get_date())
        for idx, grades in enumerate(self.__grades):
            if grades.get_id() == grade_id:
                self.__grades[idx] = new_grade
                return

        raise Exception("Grade not found")

    def save_repo(self) -> None:
        """
        save_repo: save the grades list from memory to json
        :return: None
        """
        OperationsJSON.write_json(self.__filename, self.__grades)

    def load_repo(self) -> None:
        """
        load_repo: load the grades list in memory from json
        :return: None
        """
        self.__grades = OperationsJSON.read_json(self.__filename, Grade)