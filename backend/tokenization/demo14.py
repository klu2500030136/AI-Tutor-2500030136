n = int(input("Enter a number of entries: "))
student = {}
for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    student[key] = value


print("Student data:")
for key, value in student.items():
    print(f"{key}: {value}")

    