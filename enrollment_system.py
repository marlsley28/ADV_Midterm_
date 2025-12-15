print("=== STUDENT ENROLLMENT SYSTEM ===")

name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

courses = ["BSIT", "BSCS", "BSIS"]
subjects = ["Math", "Programming", "Networking"]

print("\nAvailable Courses:")
for i, course in enumerate(courses, 1):
     print(f"{i}. {course}")

course_choice = int(input("Select course number: "))
selected_course = courses[course_choice - 1]

print("\nAvailable Subjects:")
for i, sub in enumerate(subjects, 1):
     print(f"{i}. {sub}")

num_subjects = int(input("How many subjects? "))
rate = 1500
total_payment = num_subjects * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Courses:", selected_course)
print("Subjects:", num_subjects)
print("Total Payment: ₱", total_payment)

