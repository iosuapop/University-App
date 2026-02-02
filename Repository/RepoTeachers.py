from typing import List

from Domain.Teacher import Teacher
from Utils.OperationsJSON import OperationsJSON


class RepoTeachers:
    """
    RepoTeachers: the class responsible for storing teachers in memory and in json file

    Attributes:
        filename: file name where to store and load the teachers to/from json = string
        courses: list of Teachers in memory = List[Teacher]
    """
    def __init__(self, filename: str) -> None:
        """
        Constructor

        :param filename: string
        :return: None
        """
        self.__teachers: List[Teacher] = []
        # self.loadRepo()
        self.__filename = filename

    def add_teacher(self, teacher: Teacher) -> None:
        """
        add_teacher: add a teacher to the teachers list

        :param teacher: Teacher

        :raise: Exception if teacher already exists

        :return: None
        """
        if teacher not in self.__teachers:
            self.__teachers.append(teacher)
        else:
            raise Exception("Teacher already exists")

    def get_teachers(self) -> List[Teacher]:
        """
        get_teachers: get the teachers list

        :return: List[Teacher]
        """
        return list(self.__teachers)

    def find_teacher(self, teacher_id: int) -> Teacher:
        """
        find_teacher: find a teacher by id

        :param teacher_id: int

        :exception : if the teacher with the given id is not found raise exception

        :return: Teacher
        """
        for teacher in self.__teachers:
            if teacher.get_id() == teacher_id:
                return teacher
        raise Exception(f"Teacher not found")

    def remove_teacher(self, teacher_id: int) -> None:
        """
        remove_teacher: remove a teacher by id

        :param teacher_id: int

        :raise: Exception if teacher not found

        :return: None
        """
        teacher = self.find_teacher(teacher_id)
        self.__teachers.remove(teacher)

    def modify_teacher(self, teacher_id: int, teacher: Teacher) -> None:
        """
        modify_teacher: modify a teacher by id

        :param teacher_id: int
        :param teacher: Teacher
        :return: None
        """
        new_teacher = Teacher(teacher_id, teacher.get_name(), teacher.get_email(), teacher.get_department())
        for idx, teacher in enumerate(self.__teachers):
            if teacher.get_id() == teacher_id:
                self.__teachers[idx] = new_teacher
                return

        raise Exception("Teacher not found")

    def save_repo(self):
        """
        SaveRepo: save the teachers list from memory to json
        :return:
        """
        OperationsJSON.write_json(self.__filename, self.__teachers)

    def load_repo(self):
        """
        load_repo: load the teachers list in memory from json
        :return:
        """
        self.__teachers = OperationsJSON.read_json(self.__filename, Teacher)