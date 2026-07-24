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
    
    #instance method to display the student details
    def get_summary(self):
        return f"Student ID: {self.student_id}\nName: {self.name}\nDepartment: {self.department}\nSemester: {self.semester}\nAttendance: {self.attendance}%\nCGPA: {self.cgpa}\nWeak Subjects: {', '.join(self.weak_subjects)}"
    
    