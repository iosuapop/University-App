from Domain.Student import Student
from Repository.RepoStudents import RepoStudents


def test_read_write() -> None:
    """
    Testing read/write methods
    :return: None
    """
    # repo = RepoStudents("test.txt")
    # repo.loadRepo()

    repo = RepoStudents("test.json")

    student1 = Student(1,"student1", "student1@ubbcluj.ro", 1, "computer")
    student2 = Student(2, "student2", "student2@ubbcluj.ro", 2, "science")

    repo.add_student(student1)
    repo.add_student(student2)

    repo.save_repo()
    assert repo.get_students() == [student1, student2]

    repo.remove_student(1)
    repo.remove_student(2)
    assert repo.get_students() == []

    repo.load_repo()
    assert len(repo.get_students()) == len([student1, student2])

    Student.idStudent = 1


