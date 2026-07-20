#make the class for the students
class Student:
    def __init__(self, student_id, name, department, semester, attendance, cgpa, weak_subjects): #constructor to initialize the student object
        self.student_id = student_id
        self.name = name
        self.department = department
        self.semester = semester
        self.attendance = attendance
        self.cgpa = cgpa
        self.weak_subjects = weak_subjects
