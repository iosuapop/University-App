import datetime
from typing import List, Optional, Dict

from Domain.Course import Course
from Domain.Enrollment import Enrollment
from Domain.Grade import Grade
from Domain.Student import Student
from Domain.Teacher import Teacher
from Repository.RepoCourses import RepoCourses
from Repository.RepoEnrollments import RepoEnrollments
from Repository.RepoGrades import RepoGrades
from Repository.RepoStudents import RepoStudents
from Repository.RepoTeachers import RepoTeachers

class Service:
    """
    Service: the class responsible for information exchange between repositories and UI

    Attributes:
        repo_course: repository for courses
        repo_enrollment: repository for enrollments
        repo_grade: repository for grades
        repo_student: repository for students
        repo_teacher: repository for teachers
    """
    def __init__(self, repo_course: RepoCourses, repo_enrollment: RepoEnrollments, repo_grade: RepoGrades, repo_student: RepoStudents, repo_teacher: RepoTeachers) -> None:
        """
        Constructor

        :param repo_course: RepoCourses
        :param repo_enrollment: RepoEnrollments
        :param repo_grade: RepoGrades
        :param repo_student: RepoStudents
        :param repo_teacher: RepoTeachers
        :return: None
        """
        self.__repo_course = repo_course
        self.__repo_enrollment = repo_enrollment
        self.__repo_grade = repo_grade
        self.__repo_student = repo_student
        self.__repo_teacher = repo_teacher

    def add_student(self, id: int, name: str, email: str, year_of_study: int, field: str) -> None:
        """
        add_student: adds a student to the student repository and save the changes to json file

        :param id: int
        :param name: string
        :param email: string
        :param year_of_study: int
        :param field: field

        :return: None
        """
        student = Student(id, name, email, year_of_study, field)
        self.__repo_student.add_student(student)
        self.__repo_student.save_repo()

    def get_students(self) -> List[Student]:
        """
        get_students: gets all students from the student repository

        :return: List[Student]
        """
        students = self.__repo_student.get_students()
        return students

    def find_student_id(self, id_student: int) -> Optional[Student]:
        """
        find_student_id: finds a student by id

        :param id_student: int
        :return: Optional[Student]
        """
        student = self.__repo_student.find_student(id_student)
        return student

    def find_student(self, name: str) -> Optional[int]:
        """
        findStudent: finds a student id by name

        :param name: string
        :return: Optional[int]
        """
        students = self.get_students()
        for student in students:
            if name in student.get_name():
                return student.get_id()
        return None

    def modify_student(self, id_student: int, name: str, email: str, year_of_study: int, field: str) -> None:
        """
        modify_student: modify a student by id and save the changes to json file

        :param id_student: int
        :param name: string
        :param email: string
        :param year_of_study: int
        :param field: string

        :return: None
        """
        student = Student(id_student, name, email, year_of_study, field)
        self.__repo_student.modify_student(id_student, student)
        self.__repo_student.save_repo()

    def remove_student(self, id_student: int) -> None:
        """
        remove_student: remove a student by id and save the changes to json file

        :param id_student: int

        :return: None
        """
        self.__repo_student.remove_student(id_student)
        self.__repo_student.save_repo()

        self.__remove_enrollments_for_student(id_student)

    def __remove_grades_for_enrollment(self, id_enrollment: int) -> None:
        """
        __remove_grades_for_enrollment: remove all grades for a given enrollment id

        :param id_enrollment: int
        :return: None
        """
        grades = self.__repo_grade.get_grades()
        for grade in grades:
            if grade.get_id_enrollment() == id_enrollment:
                self.__repo_grade.remove_grade(grade.get_id())

        self.__repo_grade.save_repo()

    def __remove_enrollments_for_student(self, id_student: int) -> None:
        """
        __remove_enrollments_for_student: remove all enrollments for a given student id
        :param id_student: int
        :return:
        """
        enrollments = self.get_enrollments()
        for enrollment in list(enrollments):
            if enrollment.get_id_student() == id_student:
                self.__remove_grades_for_enrollment(enrollment.get_id())
                self.__repo_enrollment.remove_enrollment(enrollment.get_id())

        self.__repo_enrollment.save_repo()

    def add_teacher(self, id: int, name: str, email: str, department: str) -> None:
        """
        add_teacher: add a teacher to the teacher repository and save the changes to json file

        :param id: int
        :param name: string
        :param email: string
        :param department: string

        :return: None
        """
        teacher = Teacher(id, name, email, department)
        self.__repo_teacher.add_teacher(teacher)
        self.__repo_teacher.save_repo()


    def assign_teacher(self, position: str, id_teacher: int, id_course: int, add: bool) -> None:
        """
        assign_teacher: assign/unassign teacher to a position in the teacher list of a course and save the changes to json file

        :param position: string, {'professor', 'associate', 'lecturer', 'assistant'}
        :param id_teacher: int
        :param id_course: int
        :param add: bool, if true than is assign else is unassign

        :exception if the course does not exist or the teacher is already assigned/unassigned it throws an exception
        :return: None
        """
        course = self.__repo_course.find_course(id_course)
        if course is None:
            raise Exception("Course does not exist")

        teachers = course.get_list_teachers()
        if add:
            if id_teacher in teachers[position]:
                raise Exception("Can't assign a professor twice on a course")
            teachers[position].append(id_teacher)
        else:
            # delete
            if id_teacher not in teachers[position]:
                raise Exception("Can't unassign a professor that is not assign")
            teachers[position].remove(id_teacher)

        course.set_list_teachers(teachers)
        self.__repo_course.save_repo()

    def get_teachers_courses(self) -> Optional[Dict[str, List[Teacher]]]:
        """
        get_teachers_courses: finds al the courses and teachers assigned to them

        :return: Dict[str, List[Teacher]]
        """
        courses = self.__repo_course.get_courses()
        lectures = {}
        for course in courses:
            teachers = course.get_list_teachers()
            academic_teachers = [self.__repo_teacher.find_teacher(item) for value in teachers.values() for item in value]

            lectures[course.get_name()] = academic_teachers

        return lectures

    def modify_teacher(self, id_teacher: int, name:str, email:str, department:str) -> None:
        """
        modify_teacher: modify a teacher by id and save the changes to json file
        :param id_teacher: int
        :param name: string
        :param email: string
        :param department: string

        :return: None
        """
        teacher = Teacher(id_teacher, name, email, department)
        self.__repo_teacher.modify_teacher(id_teacher, teacher)
        self.__repo_teacher.save_repo()

    def add_course(self, id: int, name: str, credits: int, list_teachers: Dict[str,List[int]]) -> None:
        """
        add_course: add a course to the course repository and save the changes to json file

        :param id: int
        :param name: string
        :param credits: int
        :param list_teachers: Dict[str,List[int]]

        :return: None
        """
        course = Course(id, name, credits, list_teachers)
        self.__repo_course.add_course(course)
        self.__repo_course.save_repo()

    def get_courses(self) -> List[Course]:
        """
        get_courses: get all courses from course repository

        :return: List[Course]
        """
        courses = self.__repo_course.get_courses()
        return courses

    def delete_inactive_courses(self) -> None:
        """
        delete_inactive_courses: delete the courses that doesn't have participants and save the changes to json file

        :return: None
        """
        courses = self.get_courses()
        enrollments = self.get_enrollments()

        for course in courses:
            nr = 0
            for enrollment in enrollments:
                if course.get_id() == enrollment.get_id_course():
                    nr += 1

            if nr == 0:
                self.__repo_course.remove_course(course.get_id())
                self.__repo_course.save_repo()

    def add_enrollment(self, id: int, id_student: int, id_course: int) -> None:
        """
        add_enrollment: add an enrollment to the enrollment repository and save the changes to json file

        :param id: int
        :param id_student: int
        :param id_course: int

        :exception if the course does not exist or the student is already enrolled it throws an exception
        :return: None
        """
        course = self.__repo_course.find_course(id_course)
        if course is None:
            raise Exception("Course does not exist")

        enrollments = self.__repo_enrollment.get_enrollments()

        for enrollment in enrollments:
            if enrollment.get_id_student() == id_student and enrollment.get_id_course() == id_course:
                raise Exception("Can t enroll twice a student in a course")

        enrollment = Enrollment(id, id_student, id_course)
        self.__repo_enrollment.add_enrollment(enrollment)
        self.__repo_enrollment.save_repo()


    def get_enrollments(self) -> List[Enrollment]:
        """
        get_enrollments: get all enrollments from enrollment repository

        :return: List[Enrollment]
        """
        enrollments = self.__repo_enrollment.get_enrollments()
        return enrollments

    def get_enrollments_name(self, id_course: int) -> List[str]:
        """
        get_enrollments_name: get a list of students name enrolled to the course with id idCourse

        :param id_course: int
        :return: List[str]
        """
        enrollments = self.get_enrollments()
        course_enrollments = []
        for enrollment in enrollments:
            if enrollment.get_id_course() == id_course:
                course_enrollments.append(enrollment.get_id_student())
        students = [self.__repo_student.find_student(enrollment).get_name() for enrollment in course_enrollments]

        return students

    def remove_enrollment(self, id_student: int, id_course: int) -> None:
        """
        remove_enrollment: remove an enrollment by id and save the changes to json file

        :param id_student: int
        :param id_course: int

        :exception if the course or student does not exist it throws an exception
        :return:
        """
        student = self.find_student_id(id_student)
        if student is None:
            raise Exception("Student does not exist")
        course = self.__repo_course.find_course(id_course)
        if course is None:
            raise Exception("Course does not exist")

        enrollments = self.get_enrollments()

        for enrollment in enrollments:
            if enrollment.get_id_student() == id_student and enrollment.get_id_course() == id_course:
                self.__repo_enrollment.remove_enrollment(enrollment.get_id())
                self.__repo_enrollment.save_repo()
                return

    def add_grade(self, id: int, id_enrollment: int, grade: int, date: datetime.date) -> None:
        """
        add_grade: add a grade to the grade repository and save the changes to json file

        :param id : int
        :param id_enrollment: int
        :param grade: int
        :param date: datetime.date

        :exception if the enrollment does not exist it throws an exception
        :return: None
        """
        if id_enrollment not in [enrollment.get_id() for enrollment in self.__repo_enrollment.get_enrollments()]:
            raise Exception("Can t grade a student that is not enrolled")
        grade = Grade(id, id_enrollment, grade, date)
        self.__repo_grade.add_grade(grade)
        self.__repo_grade.save_repo()

    def modify_grade(self, id_grade: int, id_enrollment: int, grade: int, date: datetime.date) -> None:
        """
        modifyGrade: modify a grade by id and save the changes to json file

        :param id_grade: int
        :param id_enrollment: int
        :param grade: int
        :param date: string


        :return: None
        """
        grade = Grade(id_grade, id_enrollment, grade, date)
        self.__repo_grade.modify_grade(id_grade, grade)
        self.__repo_grade.save_repo()

    def get_student_grades(self, id_student: int) -> Dict[int, List[int]]:
        """
        get_student_grades: gets all the id of the courses with the list of the grades recived by the student with id

        :param id_student: int
        :return: Dict[int,List[int]]
        """
        grade_student = {}
        enrollments = self.__repo_enrollment.get_enrollments()
        for enrollment in enrollments:
            if enrollment.get_id_student() == id_student:
                grades = self.__repo_grade.get_grades()
                grade_student[enrollment.get_id_course()] = []
                has_grade = False
                for grade in grades:
                    if grade.get_id_enrollment() == enrollment.get_id():
                        has_grade = True
                        grade_student[enrollment.get_id_course()].append(grade.get_grade())

                if not has_grade:
                    grade_student[enrollment.get_id_course()].append(0)
        return grade_student

    def get_course_grades(self, id_course: int) -> List[int]:
        """
        get_course_grades: get all the grades of the course wit id

        :param id_course: int
        :return: List[int]
        """
        grades = self.__repo_grade.get_grades()
        enrollments = self.get_enrollments()
        grades_course = []
        for enrollment in enrollments:
            if enrollment.get_id_course() == id_course:
                for grade in grades:
                    if grade.get_id_enrollment() == enrollment.get_id():
                        grades_course.append(grade.get_grade())

        return grades_course

    def get_final_grade(self, id_student: int) -> float:
        """
        get_final_grade: get the final grade of the idStudent
        formula = (grade1*credit1 + grade2*credit2 + ... ) / (credit1 + credit2 + ...)

        :param id_student: int

        :return: float
        """
        grades = self.get_student_grades(id_student)
        final_grade = 0
        credits = 0
        for key, val in grades.items():
            credit_per_course = self.__repo_course.find_course(key).get_credits()
            final_grade = final_grade + int (val[0]) * credit_per_course
            credits += credit_per_course

        if credits == 0:
            return 0.0
        return final_grade / credits

    def get_average_final_grade(self) -> float:
        """
        get_average_final_grade: calculate the average final grade over all the students

        :return: float
        """
        students = self.get_students()
        average = 0
        number = len(students)

        for student in students:
            final_grade = self.get_final_grade(student.get_id())
            if final_grade == 0.0:
                number -= 1
                continue
            final_per_student = self.get_final_grade(student.get_id())
            average += final_per_student
        if number == 0:
            return 0.0
        return average / number

    def get_average_per_course(self, id_course: int) -> float:
        """
        get_average_per_course: Calculate the average grade per course with id

        :param id_course: int
        :return:
        """
        grades = self.get_course_grades(id_course)
        average = 0

        for grade in grades:
            average += grade
        nr = len(grades)
        if nr == 0:
            return 0.0
        return average / nr

    def get_students_per_course(self) -> Dict[str, int]:
        """
        get_students_per_course: gets the courses with how many students are assigned to them

        :return: Dict[str, int]
        """
        courses = self.get_courses()
        enrollments = self.get_enrollments()

        students_course = {}

        for course in courses:
            for enrollment in enrollments:
                if enrollment.get_id_course() == course.get_id():
                    if course.get_name() not in students_course.keys():
                        students_course[course.get_name()] = 1
                    else:
                        students_course[course.get_name()] += 1

        return students_course

    def get_teacher_with_students(self) -> Dict[str, Dict[str, List[str]]]:
        """
        get_teacher_with_students: get all the courses with the assigned teachers name and the enrolled students name

        :return: Dict[str, T]
        """
        teacher_students = {}
        courses = self.get_courses()
        for course in courses:
            teachers = course.get_list_teachers()
            teachers_name = []
            for teacher in teachers.values():
                for item in teacher:
                    teachers_name.append(self.__repo_teacher.find_teacher(item).get_name())

            enrollments = self.get_enrollments()
            students_name = []

            for enrollment in enrollments:
                if enrollment.get_id_course() == course.get_id():
                    students_name.append(self.__repo_student.find_student(enrollment.get_id_student()).get_name())

            teacher_students[course.get_name()] = {"teachers" : teachers_name, "students" : students_name}

        return teacher_students

    def get_grades_plot(self, id_course: int) -> List[int]:
        """
        get_grades_plot: creates a visualization of a course grades
        :param id_course: int
        :return: None
        """
        grades = self.get_course_grades(id_course)
        grades.sort()

        frequency = [0] * 11

        for grade in grades:
            frequency[grade] += 1

        return frequency