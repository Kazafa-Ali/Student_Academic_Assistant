from student import Student
from student_db import student_db

def get_student(student_id):
    data = student_db.get(student_id)
    if data is None:
        return None

    student = Student(
        student_id=student_id,
        name=data["name"],
        department=data["department"],
        semester=data["Semester"],
        attendance=data["attendance"],
        cgpa=data["CGPA"],
        weak_subjects=data["weak_subjects"]
    )
    return student

