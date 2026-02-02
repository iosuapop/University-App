from typing import List

from Domain.Course import Course
from Utils.OperationsJSON import OperationsJSON


class RepoCourses:
    """
    RepoCourses: the class responsible for storing courses in memory and in json file

    Attributes:
        filename: file name where to store and load the courses to/from json = string
        courses: list of Courses in memory = List[Course]
    """
    def __init__(self, filename : str) -> None:
        """
        Constructor

        :param filename: string
        :return: None
        """
        self.__courses : List[Course] = []
        # self.loadRepo()
        self.__filename = filename

    def add_course(self, course: Course) -> None:
        """
        add_course: add a course to the courses list

        :param course: Course

        :raise: Exception if course already exists

        :return: None
        """
        if course not in self.__courses:
            self.__courses.append(course)
        else:
            raise Exception("Course already exists")

    def get_courses(self) -> List[Course]:
        """
        get_courses: get the courses list

        :return: List[Course]
        """
        return list(self.__courses)

    def find_course(self, course_id: int) -> Course:
        """
        find_course: find a course by id

        :param course_id: int

        :exception : if the course with the given id is not found raise exception

        :return: Course
        """
        for course in self.__courses:
            if course.get_id() == course_id:
                return course
        raise Exception(f"Course not found")

    def remove_course(self, course_id: int) -> None:
        """
        remove_course: remove a course by id

        :param course_id: int

        :return: None
        """
        course = self.find_course(course_id)
        self.__courses.remove(course)


    def modify_course(self, course_id: int, course: Course) -> None:
        """
        modify_course: modify a course by id

        :param course_id: int
        :param course: Course

        :return: None
        """
        new_course = Course(course_id, course.get_name(), course.get_credits(), course.get_list_teachers())
        for idx, course in enumerate(self.__courses):
            if course.get_id() == course_id:
                self.__courses[idx] = new_course
                return

        raise Exception("Course not found")

    def save_repo(self) -> None:
        """
        save_repo: save the courses list from memory to json
        :return: None
        """
        OperationsJSON.write_json(self.__filename, self.__courses)

    def load_repo(self) -> None:
        """
        loadRepo: load the courses list in memory from json
        :return:
        """
        self.__courses = OperationsJSON.read_json(self.__filename, Course)