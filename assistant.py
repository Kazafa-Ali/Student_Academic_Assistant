#It works according to the request of user
from recommendations import get_recommendations
def handle_request(student, message):
    if "summary" in message.lower():
        return student.get_summary()
    elif "attendance" in message.lower():
        return f"{student.name}'s attendance is {student.attendance}%."
    elif "cgpa" in message.lower():
        return f"{student.name}'s CGPA is {student.cgpa}."
    elif "weak subjects" in message.lower():
        return f"{student.name}'s weak subjects are: {', '.join(student.weak_subjects)}."
    elif "recommendations" in message.lower():
        return get_recommendations(student)
    elif "dean" in message.lower():
        if student.cgpa > 3.5:
            return f"{student.name} is eligible for the dean's list."
    else:
        return "I'm sorry, I didn't understand your request. Please ask for 'summary', 'attendance', 'CGPA', 'weak subjects', or 'recommendations'."
