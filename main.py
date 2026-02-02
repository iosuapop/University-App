from Repository.RepoCourses import RepoCourses
from Repository.RepoEnrollments import RepoEnrollments
from Repository.RepoGrades import RepoGrades
from Repository.RepoStudents import RepoStudents
from Repository.RepoTeachers import RepoTeachers
from Service.Service import Service
from Test.TestDomain import test_all_domain
from Test.TestRepository import test_all_repository
from Test.TestService import test_all_service
from Test.TestUtils import test_read_write
from Ui.UserInterface import UserInterface

def test():
    test_all_domain()
    test_all_repository()
    test_read_write()
    test_all_service()

if __name__ == '__main__':
    test()

    repoCourse = RepoCourses("courses.json")
    repoEnrollment = RepoEnrollments("enrollments.json")
    repoGrade = RepoGrades("grades.json")
    repoStudent = RepoStudents("students.json")
    repoTeacher = RepoTeachers("teachers.json")

    service = Service(repoCourse, repoEnrollment, repoGrade, repoStudent, repoTeacher)

    userInterface = UserInterface(service)

    userInterface.console()