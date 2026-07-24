#this work as the receptionist for the student academic assistant

from functions import get_student
from assistant import handle_request

student = get_student(int(input("Please enter your student ID: ")))

message = handle_request(student, input("How can I assist you today? (You can ask for 'summary', 'attendance', 'CGPA', 'weak subjects', or 'recommendations'): "))
print(message)