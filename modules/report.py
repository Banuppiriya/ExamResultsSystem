from modules.grade import get_grade
import os

def generate_report(students):
    if not students:
        print("No student data to generate report.")
        return

    total = len(students)
    passed = sum(1 for s in students if s['mark'] >= 50)
    failed = total - passed
    average = sum(s['mark'] for s in students) / total
    highest = max(s['mark'] for s in students)
    lowest = min(s['mark'] for s in students)

    print("\n--- Exam Report ---")
    print(f"Total Students: {total}")
    print(f"Passed: {passed} ({passed/total*100:.2f}%)")
    print(f"Failed: {failed} ({failed/total*100:.2f}%)")
    print(f"Average Mark: {average:.2f}")
    print(f"Highest Mark: {highest}")
    print(f"Lowest Mark: {lowest}\n")

    os.makedirs('output', exist_ok=True)
    with open('output/results.txt', 'w') as file:
        file.write("StudentID,Name,Course,Mark,Grade\n")
        for s in students:
            grade = get_grade(s['mark'])
            file.write(f"{s['id']},{s['name']},{s['course']},{s['mark']},{grade}\n")
    print("Results written to 'output/results.txt'.")
