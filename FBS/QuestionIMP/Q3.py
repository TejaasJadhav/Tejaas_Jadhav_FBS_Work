#  create a list of student object and arrange 
# them according to there marks without using sort and sorted this 
# in the file and handle the expection properly


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def __str__(self):
        return f"{self.name}: {self.marks}"

students = [
    Student("Aarav", 11),
    Student("Meera", 95),
    Student("Rohan", 23),
    Student("Sneha", 88),
    Student("Kabir", 65),]

try:
    for i in range(1, len(students)):
        current = students[i]
        j = i - 1
        while j >= 0 and students[j].marks < current.marks:
            students[j + 1] = students[j]
            j -= 1
        students[j + 1] = current

    with open("sorted_students.txt", "w") as f:
        for s in students:
            f.write(f"{s.name}: {s.marks}\n")

    print("High to Low Marks Sorted!")

except Exception as e:
    print("Unexpected error:", e)