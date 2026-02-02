from typing import List

from Domain.Student import Student
from Utils.OperationsJSON import OperationsJSON


class RepoStudents:
    """
    RepoStudents: the class responsible for storing students in memory and in json file

    Attributes:
        filename: file name where to store and load the students to/from json = string
        courses: list of Students in memory = List[Student]
    """
    def __init__(self, filename: str) -> None:
        """
        Constructor

        :param filename: string
        :return: None
        """
        self.__students: List[Student] = []
        # self.loadRepo()
        self.__filename = filename

    def add_student(self, student: Student) -> None:
        """
        add_student: adds a student to the students list

        :param student: Student

        :raise: Exception if student already exists

        :return: None
        """
        if student not in self.__students:
            self.__students.append(student)
        else:
            raise Exception("Student already exists")

    def get_students(self) -> List[Student]:
        """
        get_students: returns the students list

        :return: List[Student]
        """
        return list(self.__students)

    def find_student(self, student_id: int) -> Student:
        """
        find_student: finds a student by id

        :param student_id: int

        :exception : if the student with the given id is not found raise exception

        :return: Student
        """
        for student in self.__students:
            if student.get_id() == student_id:
                return student
        raise Exception(f"Student not found")

    def remove_student(self, student_id: int) -> None:
        """
        remove_student: removes a student by id

        :param student_id: int

        :raise: Exception if student not found

        :return: None
        """
        student = self.find_student(student_id)
        self.__students.remove(student)

    def modify_student(self, student_id: int, student: Student) -> None:
        """
        modify_student: modify a student by id

        :param student_id: int
        :param student: int
        :return: None
        """
        new_student = Student(student_id, student.get_name(), student.get_email(), student.get_year_of_study(), student.get_field())
        for idx, student in enumerate(self.__students):
            if student.get_id() == student_id:
                self.__students[idx] = new_student
                return

        raise Exception("Student not found")

    def save_repo(self) -> None:
        """
        save_repo: save the students list from memory to json
        :return: None
        """
        OperationsJSON.write_json(self.__filename, self.__students)

    def load_repo(self) -> None:
        """
        load_repo: load the students list in memory from json
        :return: None
        """
        self.__students = OperationsJSON.read_json(self.__filename, Student)