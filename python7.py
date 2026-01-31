# student_records.py

import json

# 1. Store student details using a dictionary
student = {
    "id": 101,
    "name": "Alice",
    "age": 20,
    "course": "Computer Science",
    "grades": {
        "Python": "A",
        "Math": "B+",
        "Data Structures": "A"
    }
}

print("Original Student Record:")
print(student)

# 2. Access keys and values
print("\nAccessing Keys and Values:")
print("Keys:", student.keys())
print("Values:", student.values())

# 3. Update entries
student["age"] = 21
student["grades"]["Math"] = "A"
print("\nAfter Updating Record:")
print(student)

# 4. Delete an entry
del student["id"]
print("\nAfter Deleting 'id':")
print(student)

# 5. Loop through dictionary
print("\nLooping Through Student Record:")
for key, value in student.items():
    print(f"{key}: {value}")

# 6. Convert dictionary to JSON
student_json = json.dumps(student, indent=4)
print("\nStudent Record in JSON Format:")
print(student_json)

# 7. Save JSON to file
with open("student_data.json", "w") as file:
    file.write(student_json)

print("\nJSON data saved to student_data.json")

# 8. Read JSON back into Python
with open("student_data.json", "r") as file:
    loaded_student = json.load(file)

# 9. Print clean formatted output
print("\nFormatted Student Record (Loaded from JSON):")
print("-" * 40)
print(f"Name   : {loaded_student['name']}")
print(f"Age    : {loaded_student['age']}")
print(f"Course : {loaded_student['course']}")
print("Grades :")
for subject, grade in loaded_student["grades"].items():
    print(f"  {subject}: {grade}")
print("-" * 40)
