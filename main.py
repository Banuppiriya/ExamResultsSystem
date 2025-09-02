from modules.read_data import read_student_data
from modules.report import generate_report
from modules.search import search_student
from modules.grade import get_grade

def main():
    filename = 'data/students.txt'
    students = read_student_data(filename)
    if not students:
        return

    generate_report(students)

    while True:
        sid = input("\nEnter Student ID to search (or 'exit' to quit): ").strip()
        if sid.lower() == 'exit':
            break
        result = search_student(students, sid)
        if result:
            grade = get_grade(result['mark'])
            print(f"Found: {result['name']} | Course: {result['course']} | Mark: {result['mark']} | Grade: {grade}")
        else:
            print(f"Student ID '{sid}' not found.")

if __name__ == "__main__":
    main()
