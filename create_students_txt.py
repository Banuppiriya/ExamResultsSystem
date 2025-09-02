import os

os.makedirs('data', exist_ok=True)  # Create 'data' folder if it doesn't exist

with open('data/students.txt', 'w') as f:
    f.write("""S001,John Doe,Python,78
S002,Jane Smith,Python,45
S003,Bob Lee,Python,88
S004,Alice Wong,Python,67
S005,Tom Hanks,Python,52
S006,Mary Jane,Python,101
S007,Peter Pan,Python,-5
S008,Invalid Student,Python,abc
S009,MissingField
""")
print("data/students.txt created successfully with sample data.")
import os

os.makedirs('data', exist_ok=True)  # Create 'data' folder if it doesn't exist

with open('data/students.txt', 'w') as f:
    f.write("""S001,John Doe,Python,78
S002,Jane Smith,Python,45
S003,Bob Lee,Python,88
S004,Alice Wong,Python,67
S005,Tom Hanks,Python,52
S006,Mary Jane,Python,101
S007,Peter Pan,Python,-5
S008,Invalid Student,Python,abc
S009,MissingField
""")
print("data/students.txt created successfully with sample data.")
