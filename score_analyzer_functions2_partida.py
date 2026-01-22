def grade_analyze(grade):
    if grade>=90: 
        return "A"
    elif grade>=80:
        return "B"
    elif grade>=70:
        return "C"
    else:
        return "F"
    
def record_builder(name,numGrade,letter_grade):
    student_record=[name,numGrade,letter_grade]
    return student_record
