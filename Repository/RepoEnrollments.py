from typing import List

from Domain.Enrollment import Enrollment
from Utils.OperationsJSON import OperationsJSON


class RepoEnrollments:
    """
    RepoEnrollments: the class responsible for storing enrollments in memory and in json file

    Attributes:
        filename: file name where to store and load the enrollments to/from json = string
        enrollments: list of Enrollments in memory = List[Enrollment]
    """
    def __init__(self, filename: str) -> None:
        """
        Constructor

        :param filename: string
        :return: None
        """
        self.__enrollments: List[Enrollment] = []
        # self.loadRepo()
        self.__filename = filename

    def add_enrollment(self, enrollment: Enrollment) -> None:
        """
        add_enrollment: add an enrollment to the enrollments list

        :param enrollment: Enrollment

        :raise: Exception if enrollment already exists

        :return: None
        """
        if enrollment not in self.__enrollments:
            self.__enrollments.append(enrollment)
        else:
            raise Exception("Enrollment already exists")

    def get_enrollments(self) -> List[Enrollment]:
        """
        get_enrollments: get a list of enrollments

        :return: List[Enrollment]
        """
        return list(self.__enrollments)

    def find_enrollment(self, enrollment_id: int) -> Enrollment:
        """
        find_enrollment: find an enrollment by id

        :param enrollment_id: int

        :exception : if the enrollment with the given id is not found raise exception

        :return: Enrollment
        """
        for enrollment in self.__enrollments:
            if enrollment.get_id() == enrollment_id:
                return enrollment
        raise Exception(f"Enrollment not found")

    def remove_enrollment(self, enrollment_id: int) -> None:
        """
        remove_enrollment: remove an enrollment by id

        :param enrollment_id: int

        :raise Exception: if enrollment doesn't exist

        :return: None
        """
        enrollment = self.find_enrollment(enrollment_id)
        self.__enrollments.remove(enrollment)

    def modify_enrollment(self, enrollment_id: int, enrollment: Enrollment) -> None:
        """
        modify_enrollment: modify an enrollment by id
        :param enrollment_id: int
        :param enrollment: Enrollment
        :return: None
        """
        new_enrollment = Enrollment(enrollment_id, enrollment.get_id_student(), enrollment.get_id_course())
        for idx, enrollment in enumerate(self.__enrollments):
            if enrollment.get_id() == enrollment_id:
                self.__enrollments[idx] = new_enrollment
                return

        raise Exception("Enrollment not found")

    def save_repo(self) -> None:
        """
        save_repo: save the enrollments list from memory to json
        :return: None
        """
        OperationsJSON.write_json(self.__filename, self.__enrollments)

    def load_repo(self) -> None:
        """
        load_repo: load the enrollments list in memory from json
        :return:
        """
        self.__enrollments = OperationsJSON.read_json(self.__filename, Enrollment)