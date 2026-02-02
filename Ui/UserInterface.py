import datetime
from typing import Dict, List, Optional

import numpy as np
import matplotlib.pyplot as plt

from Domain.Course import Course
from Service.Service import Service


class UserInterface:
    def __init__(self, service: Service):
        self.service = service

    @staticmethod
    def menu():
        print("Functionality:\n"
              "\tstudent - add, get, find(name/id), update, delete\n"
              "\tteacher - add, assign/unassign, courses teached, update\n"
              "\tcourse - add, courses, delete unactive\n"
              "\tenrollment - enroll student, get students enrolled, unenroll student\n"
              "\tgrade -  add, update, get student grade, get final grade\n"
              "\traport - average final grade, average grade on course, students enrolled per course, teacher & courses, course grades plot\n"
              "\tquit"
              "\n")

    @staticmethod
    def menu_student():
        print("\tStudent:\n"
              "\t\t1 add student\n"
              "\t\t2 get all students\n"
              "\t\t3 find student by name\n"
              "\t\t4 find student by id\n"
              "\t\t5 update student\n"
              "\t\t6 delete student\n"
              "\n")

    def option_student(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.add_student()
            case 2:
                self.get_students()
            case 3:
                self.find_student_by_name()
            case 4:
                self.find_student_by_id()
            case 5:
                self.update_student()
            case 6:
                self.delete_student()
            case _:
                return

    @staticmethod
    def read_int(prompt: str) -> Optional[int]:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            return None

    @staticmethod
    def read_date(prompt: str) -> Optional[datetime.date]:
        date_str = input(prompt)
        try:
            day, month, year = date_str.split("-")
            return datetime.date(int(year), int(month), int(day))
        except Exception as e:
            print(f"Invalid date format: {e}")
            return None

    def add_student(self):
        print("Add student:")
        id_student = self.read_int("Id: ")
        if id_student is None:
            return
        name = input("Name: ")
        email = input("Email: ")
        year_of_study = self.read_int("Year of study: ")
        if year_of_study is None:
            return
        field = input("Field: ")

        self.service.add_student(id_student, name, email, year_of_study, field)

    def get_students(self):
        print("Get all students:")
        students = self.service.get_students()

        for student in students:
            print(student)

    def find_student_by_name(self):
        print("Get student by name:")

        name = input("Name: ")
        id_student = self.service.find_student(name)
        print(f"Student {name} have id {id_student}")

    def find_student_by_id(self):
        print("Get student by id:")
        id_student = self.read_int("Id : ")
        if id_student is None:
            return

        student = self.service.find_student_id(id_student)
        print(f"Student with id {id_student} is: {student}")

    def update_student(self):
        print("Update student:")

        id_student = self.read_int("Id : ")
        if id_student is None:
            return
        name = input("Name: ")
        email = input("Email: ")
        year_of_study = self.read_int("Year of study: ")
        if year_of_study is None:
            return
        field = input("Field: ")

        self.service.modify_student(id_student, name, email, year_of_study, field)

    def delete_student(self):
        print("Delete student:")
        id_student = self.read_int("Id: ")
        if id_student is None:
            return
        self.service.remove_student(id_student)

    @staticmethod
    def menu_teacher():
        print("\tTeacher:\n"
              "\t\t1 add teacher\n"
              "\t\t2 assign/unassign teacher to courses\n"
              "\t\t3 get teachers with teaching courses \n"
              "\t\t4 update teacher info\n"
              "\n")

    def option_teacher(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.add_teacher()
            case 2:
                self.assign_unassign_teacher()
            case 3:
                self.get_courses_teached()
            case 4:
                self.update_teacher()
            case _:
                return

    def add_teacher(self):
        print("Add teacher:")
        id_teacher = self.read_int("Id: ")
        if id_teacher is None:
            return
        name = input("Name: ")
        email = input("Email: ")
        department = input("Department: ")

        self.service.add_teacher(id_teacher, name, email, department)

    def assign_unassign_teacher(self):
        print("Assign/Unassign teacher to course:")
        position = ''

        position_choice = self.read_int("Position: 1 for professor, 2 for associate, 3 for lecturer, 4 for assistant: ")
        if position_choice is None:
            return
        id_teacher = self.read_int("Teacher ID: ")
        if id_teacher is None:
            return
        id_course = self.read_int("Course ID: ")
        if id_course is None:
            return

        add = input("Assign or unassign (a/u): ").lower()
        match position_choice:
            case 1:
                position = 'professor'
            case 2:
                position = 'associate'
            case 3:
                position = 'lecturer'
            case 4:
                position = 'assistant'
            case _:
                print("Invalid position choice")
                return

        if add == 'a':
            add = True
        elif add == 'u':
            add = False

        self.service.assign_teacher(position, id_teacher, id_course, add)

    def get_courses_teached(self):
        print("Get Teachers with teaching courses:")
        teacher_courses = self.service.get_teachers_courses()

        for teacher, courses in teacher_courses.items():
            print(f"Courses: {courses} have teachers: {teacher}")

    def update_teacher(self):
        print("Update teacher:")
        id_teacher = self.read_int("Id : ")
        if id_teacher is None:
            return
        name = input("Name: ")
        email = input("Email: ")
        department = input("Department: ")

        self.service.modify_teacher(id_teacher, name, email, department)

    @staticmethod
    def menu_course():
        print("\tCourses:\n"
              "\t\t1 add course\n"
              "\t\t2 assign/unassign teacher to course\n"
              "\t\t3 get available courses\n"
              "\t\t4 delete unactive courses\n"
              "\n")

    def option_course(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.add_course()
            case 2:
                self.assign_unassign_teacher()
            case 3:
                self.get_courses()
            case 4:
                self.delete_unactive_courses()
            case _:
                return

    def add_course(self):
        print("Add course:")
        id_course = self.read_int("Id: ")
        if id_course is None:
            return
        name = input("Name: ")
        course_credits = self.read_int("Credits: ")
        if course_credits is None:
            return
        list_teachers: Dict[str, List[int]] = Course.empty_teachers

        self.service.add_course(id_course, name, course_credits, list_teachers)

    def get_courses(self):
        print("Get all courses:")

        courses = self.service.get_courses()

        for course in courses:
            print(course)

    def delete_unactive_courses(self):
        print("Delete unactive courses:")

        self.service.delete_inactive_courses()

    @staticmethod
    def menu_enrollment():
        print("\tEnrollment:\n"
              "\t\t1 enroll student to a course\n"
              "\t\t2 get students enrolled to a course\n"
              "\t\t3 unenroll student\n"
              "\n")

    def option_enrollment(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.add_enrollment()
            case 2:
                self.get_students_enrolled_to_course()
            case 3:
                self.remove_enrollment()
            case _:
                return

    def add_enrollment(self):
        print("Enroll student to a course:")
        id_enrollment = self.read_int("Id: ")
        if id_enrollment is None:
            return
        id_student = self.read_int("Student ID: ")
        if id_student is None:
            return
        id_course = self.read_int("Course ID: ")
        if id_course is None:
            return

        self.service.add_enrollment(id_enrollment, id_student, id_course)

    def get_students_enrolled_to_course(self):
        print("Get students enrolled to a course:")
        id_course = self.read_int("Id: ")
        if id_course is None:
            return

        students = self.service.get_enrollments_name(id_course)
        print(f"Students enrolled to course ID {id_course}: {students}")

    def remove_enrollment(self):
        print("Unenroll student from a course:")
        id_student = self.read_int("Student ID: ")
        if id_student is None:
            return
        id_course = self.read_int("Course ID: ")
        if id_course is None:
            return
        self.service.remove_enrollment(id_student, id_course)

    @staticmethod
    def menu_grade():
        print("\tGrade:\n"
              "\t\t1 add grade\n"
              "\t\t2 update existent grade\n"
              "\t\t3 get student grades\n"
              "\t\t4 get course grades\n"
              "\t\t5 get final grade for student\n"
              "\n")

    def option_grade(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.add_grade()
            case 2:
                self.update_grade()
            case 3:
                self.get_student_grades()
            case 4:
                self.get_course_grades()
            case 5:
                self.get_final_grade()
            case _:
                return

    def add_grade(self):
        print("Add grade:")
        id_grade = self.read_int("Id: ")
        if id_grade is None:
            return
        id_enrollment = self.read_int("Enrollment ID: ")
        if id_enrollment is None:
            return
        grade = self.read_int("Grade: ")
        if grade is None:
            return

        date = self.read_date("Date (dd-mm-yyyy): ")
        if date is None:
            return

        self.service.add_grade(id_grade, id_enrollment, grade, date)

    def update_grade(self):
        print("Update grade:")
        id_grade = self.read_int("Id: ")
        if id_grade is None:
            return
        id_enrollment = self.read_int("Enrollment ID: ")
        if id_enrollment is None:
            return
        grade = self.read_int("Grade: ")
        if grade is None:
            return

        date = self.read_date("Date (dd-mm-yyyy): ")
        if date is None:
            return

        self.service.modify_grade(id_grade, id_enrollment, grade, date)

    def get_student_grades(self):
        print("Get student grades:")
        id_student = self.read_int("Id: ")
        if id_student is None:
            return

        grades_student = self.service.get_student_grades(id_student)
        student_id, grades = grades_student.items()

        print(f"Student ID: {student_id}, Grades: {grades}")

    def get_course_grades(self):
        print("Get course grades:")
        id_course = self.read_int("Id: ")
        if id_course is None:
            return

        grades = self.service.get_course_grades(id_course)

        print(f"Grades for course ID {id_course}: {grades}")

    def get_final_grade(self):
        print("Get final grade for student:")
        id_student = self.read_int("Id: ")
        if id_student is None:
            return

        grade = self.service.get_final_grade(id_student)

        print(f"Final grade for student ID {id_student} is: {grade}")

    @staticmethod
    def menu_raport():
        print("\tRaport:\n"
              "\t\t1 get average final grade from students\n"
              "\t\t2 average grade on course\n"
              "\t\t3 get students number enrolled per course\n"
              "\t\t4 teacher & courses\n"
              "\t\t5 course grades plot\n"
              "\n")

    def option_raport(self):
        choice = self.read_int("Choice: ")
        if choice is None:
            return

        match choice:
            case 1:
                self.average_final_grade()
            case 2:
                self.average_grade_course()
            case 3:
                self.students_enrolled_per_course()
            case 4:
                self.teacher_courses()
            case 5:
                self.course_grades_plot()
            case _:
                return

    def average_final_grade(self):
        print("Average final grade of all students:")

        grade = self.service.get_average_final_grade()
        print(f"Average final grade of all students is: {grade}")

    def average_grade_course(self):
        print("Average grade per course:")
        id_course = self.read_int("Id: ")
        if id_course is None:
            return
        grade = self.service.get_average_per_course(id_course)
        print(f"Average grade per course is: {grade}")

    def students_enrolled_per_course(self):
        print("Students enrolled per course:")

        course_students = self.service.get_students_per_course()
        for course, students in course_students.items():
            print(f"Course: {course}, Students enrolled: {students}")

    def teacher_courses(self):
        print("Teachers and their courses:")

        teacher_students: Dict[str, Dict[str, List[str]]] = self.service.get_teacher_with_students()

        for course, values in teacher_students.items():
            teachers = values['teachers']
            students = values['students']
            print(f"Course: {course}\n"
                  f"Teachers: {teachers},\n"
                  f"Students: {students}")

    def course_grades_plot(self):
        print("Course grades plot:")
        try:
            id_course = int (input("Course ID: "))
        except Exception as e:
            print(e)
            return

        frequency = self.service.get_grades_plot(id_course)

        x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        y = frequency

        plt.plot(x, y, marker='o', linestyle='-', label='Data Points')
        plt.xlabel("Grades")
        plt.ylabel("Frequency")
        plt.title("Distribution of Grades")
        plt.legend()
        plt.show()

    def console(self):
        running = True

        while running:
            self.menu()
            choice = input("\tEnter your choice: ").lower()
            try:

                match choice:
                    case "student":
                        UserInterface.menu_student()
                        self.option_student()
                    case "teacher":
                        UserInterface.menu_teacher()
                        self.option_teacher()
                    case "course":
                        self.menu_course()
                        self.option_course()
                    case "enrollment":
                        UserInterface.menu_enrollment()
                        self.option_enrollment()
                    case "grade":
                        UserInterface.menu_grade()
                        self.option_grade()
                    case "quit":
                        running = False
                    case _:
                        print("Invalid choice")
            except Exception as e:
                print(f"Exception: {e}")