courses = set()

while True:
    course = input("Enter course (or stop): ")
    if course == "stop":
        break
    courses.add(course)

print("Registered Courses:", courses)
