import datetime
from typing import Dict, List
from copy import deepcopy

from Domain.Course import Course
from Domain.Enrollment import Enrollment
from Domain.Entity import Entity
from Domain.Grade import Grade
from Domain.Student import Student
from Domain.Teacher import Teacher


def test_entity():
    entity: Entity = Entity(0)
    assert entity != 1
    assert entity != Entity(1)
    # print(entity)

    assert entity.__str__() == "Entity(ID : 0)"
    # print("ID = " + str(entity.getId()))

def test_course():
    course = Course(0,"Algebra",5,Course.empty_teachers)
    # print(course)

    course.set_name("Algebra 1")
    # print(course.getName())

    course.set_credits(6)
    # print(course.getCredits())

    try:
        course.set_credits(-1)
        # assert False
    except ValueError:
        assert True

    teachers: Dict[str, List[int]] = deepcopy(Course.empty_teachers)
    teachers['professor'].append(1)

    # print(Course.emptyTeachers)

    course.set_list_teachers(teachers)
    # print(course.getListTeachers())

    # print(course.__str__())
    assert (course.__str__() ==
            "Entity(ID : 0) Course(Name : Algebra 1, credits : 6, listTeachers : {'professor': [1], 'associate': [], 'lecturer': [], 'assistant': []})")

def test_enrollment():
    enrollment = Enrollment(0,1,1)
    # print(enrollment)

    assert enrollment != 1
    assert enrollment != Enrollment(1,1,1)

    enrollment.set_id_student(0)
    # print(enrollment.getIdStudent())

    enrollment.set_id_course(0)
    # print(enrollment.getIdCourse())

    # print(enrollment.__str__())
    assert enrollment.__str__() == "Entity(ID : 0) Entrollment(IdStudent : 0, IdCourse : 0)"

def test_grade():
    date = datetime.date(2025, 5, 7)
    grade = Grade(0, 0,1, date)

    assert grade != 1
    assert grade != Grade(1, 0,1, date)
    # print(grade)

    grade.set_id_enrollment(0)
    # print(grade.getIdEnrollment())

    grade.set_grade(10)
    # print(grade.getGrade())

    try:
        grade.set_grade(-1)
        # assert False
    except ValueError:
        assert True

    try:
        grade.set_grade(11)
        # assert False
    except ValueError:
        assert True

    date = datetime.date(2024,11,3)
    grade.set_date(date)
    # print(grade.getDate())

    # print(grade.__str__())
    assert grade.__str__() == "Entity(ID : 0) Grade(IdEnrollment : 0, Grade : 10, Date : 2024-11-03)"

def test_student():
    student = Student(0, "stud","stud@ubb.com", 1, "science")
    # print(student)

    assert student != 1
    assert student != Student(1, "stud","stud@ubb.com", 1, "science")

    student.set_name("Student")
    # print(student.getName())

    student.set_email("student@ubbcluj.com")
    # print(student.getEmail())

    student.set_year_of_study(2)
    # print(student.getYearOfStudy())

    try:
        student.set_year_of_study(-1)
        # assert False
    except ValueError:
        assert True

    try:
        student.set_year_of_study(7)
        # assert False
    except ValueError:
        assert True

    student.set_field("Computer Science")
    # print(student.getField())

    # print(student.__str__())
    assert (student.__str__() ==
            "Entity(ID : 0) Student(Nume : Student, Email : student@ubbcluj.com, YearOfStudy : 2, Field : Computer Science)")

    Student.idStudent = 1

def test_teacher():
    teacher = Teacher(0,"Teach","teach@ubb.com", "math")
    # print(teacher)

    assert teacher != 1
    assert teacher != Teacher(1,"Teach","teach@ubb.com", "math")

    teacher.set_name("Teacher")
    # print(teacher.getName())

    teacher.set_email("teacher@ubbcluj.com")
    # print(teacher.getEmail())

    teacher.set_department("Mathematics")
    # print(teacher.getDepartment())

    # print(teacher.__str__())
    assert teacher.__str__() == "Entity(ID : 0) Teacher(Nume : Teacher, Email : teacher@ubbcluj.com, Department : Mathematics)"

    Teacher.idTeacher = 1

def test_all_domain() -> None:
    """
    Testing all domains classes
    :return: None
    """
    test_entity()
    test_course()
    test_enrollment()
    test_grade()
    test_student()
    test_teacher()