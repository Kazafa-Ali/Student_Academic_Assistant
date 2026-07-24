def get_recommendations(student):
    recommendations = []
    
    # Check attendance
    if student.attendance < 75:
        recommendations.append("Your attendance is below 75%. Please attend more classes to improve your attendance.")
    
    # Check CGPA
    if student.cgpa < 2.0:
        recommendations.append("Your CGPA is below 2.0. Consider seeking academic support or tutoring to improve your grades.")
    
    # Check weak subjects
    if student.weak_subjects:
        recommendations.append(f"You have weak subjects: {', '.join(student.weak_subjects)}. Consider focusing on these subjects and seeking help from professors or tutors.")
    
    if not recommendations:
        recommendations.append("You are performing well academically. Keep up the good work!")
    
    return "\n".join(recommendations)