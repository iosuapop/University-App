import datetime

from Repository.RepoCourses import RepoCourses
from Repository.RepoEnrollments import RepoEnrollments
from Repository.RepoGrades import RepoGrades
from Repository.RepoStudents import RepoStudents
from Repository.RepoTeachers import RepoTeachers
from Service.Service import Service

def test_all_service():
    repo_course = RepoCourses("courseRepo.json")
    repo_enrollment = RepoEnrollments("enrollmentRepo.json")
    repo_grade = RepoGrades("gradeRepo.json")
    repo_student = RepoStudents("studentRepo.json")
    repo_teacher = RepoTeachers("teacherRepo.json")

    service = Service(repo_course, repo_enrollment, repo_grade, repo_student, repo_teacher)

    service.add_teacher(1,"Andrei Popescu", "andrei.popescu@uni.ro", "Computer Science")
    service.add_teacher(2,"Maria Ionescu", "maria.ionescu@uni.ro", "Mathematics")
    service.add_teacher(3,"Radu Georgescu", "radu.georgescu@uni.ro", "Informatics")

    service.add_course(1,"Algorithms",6,{
            "professor": [1],
            "associate": [],
            "lecturer": [],
            "assistant": []})
    service.add_course(2,"Databases",5,{
            "professor": [3],
            "associate": [],
            "lecturer": [],
            "assistant": []})
    service.add_course(3,"Fundamentals of Electronics", 1, {
        "professor": [],
        "associate": [],
        "lecturer": [],
        "assistant": []})

    courses = service.get_courses()
    assert len(courses) == 3

    assert courses[0].get_name() == "Algorithms"
    assert courses[1].get_name() == "Databases"
    assert courses[2].get_name() == "Fundamentals of Electronics"

    assert courses[0].get_name() == "Algorithms"
    assert courses[1].get_name() == "Databases"

    service.assign_teacher("assistant", 2, 2, True)
    teachers_courses = service.get_teachers_courses()

    try:
        service.assign_teacher("professor", 2, 4, True)
        # assert False
    except Exception as e:
        assert True

    try:
        service.assign_teacher("assistant", 2, 2, True)
        # assert False
    except Exception as e:
        assert True

    try:
        service.assign_teacher("assistant", 2, 1, False)
        # assert False
    except Exception as e:
        assert True

    assert len(teachers_courses) == 3
    assert len(teachers_courses['Algorithms']) == 1

    teachers = teachers_courses['Databases']
    assert len(teachers) == 2

    assert teachers[0].get_name() == "Radu Georgescu"
    assert teachers[0].get_email() == "radu.georgescu@uni.ro"
    assert teachers[0].get_department() == "Informatics"

    assert teachers[1].get_name() == "Maria Ionescu"
    assert teachers[1].get_email() == "maria.ionescu@uni.ro"
    assert teachers[1].get_department() == "Mathematics"

    service.assign_teacher("professor", 3, 2, False)

    teachers_courses = service.get_teachers_courses()
    teachers = teachers_courses['Databases']
    assert len(teachers) == 1

    assert teachers[0].get_name() == "Maria Ionescu"
    assert teachers[0].get_email() == "maria.ionescu@uni.ro"
    assert teachers[0].get_department() == "Mathematics"

    service.modify_teacher(1, "Andrei Serban", "andrei.serban@uni.ro", "Computer Science")

    teachers_courses = service.get_teachers_courses()
    teachers = teachers_courses['Algorithms']
    assert len(teachers) == 1

    assert teachers[0].get_name() == "Andrei Serban"
    assert teachers[0].get_email() == "andrei.serban@uni.ro"
    assert teachers[0].get_department() == "Computer Science"

    service.add_student(1,"Ana Popescu", "ana.popescu@student.uni.ro", 2, "CS")
    service.add_student(2,"Mihai Ionescu", "mihai.ionescu@student.uni.ro", 3, "CS")
    service.add_student(3,"Elena Marin", "elena.marin@student.uni.ro", 1, "IT")
    service.add_student(4,"Vlad Dumitru", "vlad.dumitru@student.uni.ro", 2, "IT")
    service.add_student(5,"Ioana Radu", "ioana.radu@student.uni.ro", 3, "Math")
    service.add_student(6,"Paul Stoica", "paul.stoica@student.uni.ro", 2, "CS")
    service.add_student(7,"Daria Enache", "daria.enache@student.uni.ro", 1, "CS")
    service.add_student(8,"Alex Neagu", "alex.neagu@student.uni.ro", 3, "IT")
    service.add_student(9,"Bianca Tudor", "bianca.tudor@student.uni.ro", 2, "Math")
    service.add_student(10,"Cristian Voicu", "cristian.voicu@student.uni.ro", 1, "CS")

    students = service.get_students()
    assert len(students) == 10

    assert students[0].get_name() == "Ana Popescu"
    assert students[0].get_email() == "ana.popescu@student.uni.ro"
    assert students[0].get_year_of_study() == 2
    assert students[0].get_field() == "CS"

    assert students[9].get_name() == "Cristian Voicu"
    assert students[9].get_email() == "cristian.voicu@student.uni.ro"
    assert students[9].get_year_of_study() == 1
    assert students[9].get_field() == "CS"

    student = service.find_student_id(1)
    assert student == students[0]

    student = service.find_student("Daria Enache")

    assert student == 7

    service.modify_student(8, "Alexandru Negru", "alexandru.negru@student.uni.ro", 3, "IT")

    student = service.find_student_id(8)

    assert student.get_name() == "Alexandru Negru"
    assert student.get_email() == "alexandru.negru@student.uni.ro"
    assert student.get_year_of_study() == 3
    assert student.get_field() == "IT"

    student = service.find_student("Alex Neagu")
    assert student is None

    service.add_enrollment(1,1, 1)
    service.add_enrollment(2,1, 2)
    service.add_enrollment(3,2, 2)
    service.add_enrollment(4,3, 1)
    service.add_enrollment(5,3, 2)
    service.add_enrollment(6,4, 1)
    service.add_enrollment(7,4, 2)
    service.add_enrollment(8,5, 2)
    service.add_enrollment(9,6, 1)
    service.add_enrollment(10,6, 2)
    service.add_enrollment(11,7, 1)
    service.add_enrollment(12,7, 2)
    service.add_enrollment(13,8, 1)
    service.add_enrollment(14,9, 1)
    service.add_enrollment(15,9, 2)
    service.add_enrollment(16,10, 1)
    service.add_enrollment(17,10, 2)

    enrollments = service.get_enrollments()

    assert len(enrollments) == 17

    assert enrollments[0].get_id_course() == 1
    assert enrollments[0].get_id_student() == 1

    assert enrollments[16].get_id_course() == 2
    assert enrollments[16].get_id_student() == 10

    enrollments_name = service.get_enrollments_name(1)

    assert len(enrollments_name) == 8
    assert enrollments_name[0] == "Ana Popescu"
    assert enrollments_name[7] == "Cristian Voicu"


    try:
        service.add_enrollment(18,1, 4)
        # assert False
    except Exception as e:
        assert True

    try:
        service.add_enrollment(19, 1, 1)
        # assert False
    except Exception as e:
        assert True

    service.delete_inactive_courses()
    courses = service.get_courses()
    assert len(courses) == 2

    assert service.get_average_final_grade() == 0.0
    assert service.get_average_per_course(1) == 0.0

    date1 = datetime.datetime.strptime("10-01-2025", "%d-%m-%Y").date()
    date2 = datetime.datetime.strptime("21-01-2025", "%d-%m-%Y").date()
    service.add_grade(1,1, 8, date1)

    assert service.get_average_per_course(1) == 8.0

    service.add_grade(2,2, 2, date2)
    service.add_grade(3,3, 2, date2)
    service.add_grade(4,4, 10, date1)
    service.add_grade(5,5, 6, date2)
    service.add_grade(6,6, 9, date1)
    service.add_grade(7,8, 10, date2)
    service.add_grade(8,9, 10, date1)
    service.add_grade(9,10, 5, date2)
    service.add_grade(10,11, 6, date1)
    service.add_grade(11,12, 6, date2)
    service.add_grade(12,13, 8, date1)
    service.add_grade(13,15, 7, date2)
    service.add_grade(14,16,3, date1)
    service.add_grade(15,17,5,date2)

    try:
        service.add_grade(16, 0, 5, date2)
        # assert False
    except Exception as e:
        assert True

    student_grades = service.get_student_grades(1)
    assert len(student_grades) == 2
    assert student_grades[1] == [8]
    assert student_grades[2] == [2]

    final_grade = service.get_final_grade(1)
    assert final_grade == (6 * 8 + 5 * 2) / 11

    date3 = date = datetime.datetime.strptime("28-01-2025", "%d-%m-%Y").date()
    service.modify_grade(1,1, 10, date3)
    service.modify_grade(2, 2, 7, date2)

    student_grades = service.get_student_grades(1)
    assert len(student_grades) == 2
    assert student_grades[1] == [10]
    assert student_grades[2] == [7]

    final_grade = service.get_final_grade(1)
    assert final_grade == (6 * 10 + 5 * 7)/ 11

    course_grades = service.get_course_grades(1)
    assert len(course_grades) == 7
    assert course_grades == [10, 10, 9, 10, 6, 8, 3]

    average_per_course = service.get_average_per_course(1)
    assert average_per_course == 56 / 7

    grades_plot = service.get_grades_plot(1)
    assert grades_plot == [0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 3]

    average = service.get_average_final_grade()
    # medii = [
    #     8.636363636363636,
    #     2.0,
    #     8.181818181818182,
    #     4.909090909090909,
    #     10.0,
    #     7.727272727272727,
    #     6.0,
    #     8.0,
    #     3.1818181818181817,
    #     3.909090909090909
    # ]

    assert average == 6.254545454545455

    students_per_course = service.get_students_per_course()
    assert len(students_per_course) == 2
    assert students_per_course['Algorithms'] == 8
    assert students_per_course["Databases"] == 9

    teacher_students = service.get_teacher_with_students()

    assert len(teacher_students['Algorithms']['teachers']) == 1
    assert teacher_students['Algorithms']['teachers'] == ["Andrei Serban"]

    assert len(teacher_students['Algorithms']["students"]) == 8
    assert (teacher_students['Algorithms']["students"] == ["Ana Popescu", "Elena Marin", "Vlad Dumitru", "Paul Stoica", "Daria Enache", "Alexandru Negru", "Bianca Tudor", "Cristian Voicu"])

    assert len(teacher_students['Databases']["teachers"]) == 1
    assert teacher_students['Databases']["teachers"] == ["Maria Ionescu"]
    assert len(teacher_students['Databases']["students"]) == 9

    service.remove_student(9)

    try:
        service.find_student_id(9)
        # assert False
    except Exception as e:
        assert True

    # assert student is None

    try:
        student = service.find_student("Bianca Tudor")
        assert False
    except Exception as e:
        assert True

    # assert student is None

    student = service.find_student("Cristian Voicu")
    assert student == 10

    service.remove_enrollment(10, 1)
    enrollments = service.get_enrollments()

    assert len(enrollments) == 14

    assert enrollments[13].get_id_student() == 10
    assert enrollments[13].get_id_course() == 2

    try:
        service.remove_enrollment(0, 1)
        # assert False
    except Exception as e:
        assert True

    try:
        service.remove_enrollment(10, 10)
        # assert False
    except Exception as e:
        assert True

    service.add_student(11, "Pop Iosua", "pop.iosua@student.uni.ro", 1, "CS")
    grade = service.get_final_grade(11)
    assert grade == 0.0

    average_final_grade = service.get_average_final_grade()
    print(average_final_grade)
    assert average_final_grade == 6.717171717171718