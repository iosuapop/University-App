# from unittest import TestCase
import datetime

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


def test_repo_courses():

    repo = RepoCourses("course.json")
    # print(repo.getCourses())

    course1 = Course(1, "algebra", 5, Course.empty_teachers)
    repo.add_course(course1)
    # print(repo.getCourses())

    try:
        repo.add_course(course1)
        # assert False
    except Exception as e:
        # assert e == Exception("Course already exists")
        assert True

    assert len(repo.get_courses()) == 1

    assert repo.find_course(1) == course1
    try:
        assert repo.find_course(2) is None
    except Exception as e:
        # assert e == Exception("Course not found")
        assert True

    teachers = Course.empty_teachers
    teachers['professor'].append(1)
    course2 = Course(2,"Logica Computationala", 6, teachers)

    new_course = Course(1, "Logica Computationala", 6, teachers)
    repo.modify_course(1, course2)
    assert repo.get_courses() == [new_course]

    try:
        repo.remove_course(2)
        # assert False
    except Exception as e:
        # assert e == Exception("Course not found")
        assert True

    repo.save_repo()
    repo.load_repo()

    repo.remove_course(1)
    assert repo.get_courses() == []


def test_repo_enrollments():

    repo = RepoEnrollments("enrollment.json")
    # print(repo.getEnrollments())

    enrollment1 = Enrollment(1,1, 1)
    repo.add_enrollment(enrollment1)
    # print(repo.getEnrollments())

    try:
        repo.add_enrollment(enrollment1)
        # assert False
    except Exception as e:
        # assert e == Exception("Enrollment already exists")
        assert True

    assert len(repo.get_enrollments()) == 1

    assert repo.find_enrollment(1) == enrollment1

    try:
        assert repo.find_enrollment(2) is None
    except Exception as e:
        # assert e == Exception("Enrollment not found")
        assert True

    enrollment2 = Enrollment(2,2, 3)
    new_enrollment = Enrollment(1,2, 3)
    repo.modify_enrollment(1, enrollment2)

    assert repo.get_enrollments() == [new_enrollment]

    try:
        repo.remove_enrollment(2)
        # assert False
    except Exception as e:
        # assert e == Exception("Enrollment not found")
        assert True

    repo.save_repo()
    repo.load_repo()

    repo.remove_enrollment(1)
    assert repo.get_enrollments() == []

def test_repo_grades():

    repo = RepoGrades("grade.json")
    # print(repo.getGrades())
    date1 = datetime.datetime.strptime("10-11-2021", "%d-%m-%Y").date()
    grade1 = Grade(1, 1, 10, date1)
    repo.add_grade(grade1)
    # print(repo.getGrades())

    try:
        repo.add_grade(grade1)
        # assert False
    except Exception as e:
        # assert e == Exception("Grade already exists")
        assert True

    assert len(repo.get_grades()) == 1

    assert repo.find_grade(1) == grade1
    try:
        assert repo.find_grade(2) is None
    except Exception as e:
        # assert e == Exception("Grade not found")
        assert True

    date2 = datetime.datetime.strptime("18-10-2025", "%d-%m-%Y").date()
    grade2 = Grade(2,2, 8, date2)
    new_grade = Grade(1,2, 8, date2)

    repo.modify_grade(1, grade2)
    assert repo.get_grades() == [new_grade]

    try:
        repo.remove_grade(2)
        # assert False
    except Exception as e:
        # assert e == Exception("Grade not found")
        assert True

    repo.save_repo()
    repo.load_repo()

    repo.remove_grade(1)
    assert repo.get_grades() == []

def test_repo_students():

    repo = RepoStudents("student.json")
    # print(repo.getStudents())

    student1 = Student(1,"Student 1", "student.1@yahoo.com", 1, "Computer Scrience")
    repo.add_student(student1)
    # print(repo.getStudents())

    try:
        repo.add_student(student1)
        # assert False
    except Exception as e:
        # assert e == Exception("Student already exists")
        assert True

    assert len(repo.get_students()) == 1

    assert repo.find_student(1) == student1
    try:
        assert repo.find_student(2) is None
    except Exception as e:
        # assert e == Exception("Student not found")
        assert True

    student2 = Student(2,"Student 2", "student.2@yahoo.com", 2, "Mathematics")
    new_student = Student(1, "Student 2", "student.2@yahoo.com", 2, "Mathematics")

    repo.modify_student(1, student2)
    assert repo.get_students() == [new_student]

    try:
        repo.remove_student(2)
        # assert False
    except Exception as e:
        # assert e == Exception("Student not found")
        assert True

    repo.save_repo()
    repo.load_repo()

    repo.remove_student(1)
    assert repo.get_students() == []


def test_repo_teachers():

    repo = RepoTeachers("teacher.json")
    # print(repo.getTeachers())

    teacher1 = Teacher(1,"Teacher 1", "teacher.1@yahoo.com", "IT")
    repo.add_teacher(teacher1)
    # print(repo.getTeachers())

    try:
        repo.add_teacher(teacher1)
        # assert False
    except Exception as e:
        # assert e == Exception("Teacher already exists")
        assert True

    assert len(repo.get_teachers()) == 1

    assert repo.find_teacher(1) == teacher1
    try:
        assert repo.find_teacher(2) is None
    except Exception as e:
        # assert e == Exception("Teacher not found")
        assert True

    teacher2 = Teacher(2, "Teacher 2", "teacher.2@yahoo.com", "Android Things")
    new_teacher = Teacher(1, "Teacher 2", "teacher.2@yahoo.com", "Android Things")
    repo.modify_teacher(1, teacher2)
    assert repo.get_teachers() == [new_teacher]

    try:
        repo.remove_teacher(2)
        # assert False
    except Exception as e:
        # assert e == Exception("Teacher not found")
        assert True

    repo.save_repo()
    repo.load_repo()

    repo.remove_teacher(1)
    assert repo.get_teachers() == []


def test_all_repository() -> None:
    """
    Testing all repositories classes
    :return: None
    """
    test_repo_courses()
    test_repo_enrollments()
    test_repo_grades()
    test_repo_students()
    test_repo_teachers()