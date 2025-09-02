def search_student(students, student_id, index=0):
    if index >= len(students):
        return None
    if students[index]['id'] == student_id:
        return students[index]
    return search_student(students, student_id, index + 1)
