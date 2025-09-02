import os

def read_student_data(filename):
    students = []
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found.")
        return students

    with open(filename, 'r') as file:
        lines = file.readlines()
        if not lines:
            print("Error: Input file is empty.")
            return students

        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 4:
                print(f"Warning: Missing fields in line {line_num}: '{line}'")
                continue
            student_id, name, course, mark_str = parts
            try:
                mark = int(mark_str)
                if mark < 0 or mark > 100:
                    print(f"Warning: Invalid mark in line {line_num}: '{mark}'")
                    continue
            except ValueError:
                print(f"Warning: Non-integer mark in line {line_num}: '{mark_str}'")
                continue
            students.append({
                'id': student_id,
                'name': name,
                'course': course,
                'mark': mark
            })
    return students
