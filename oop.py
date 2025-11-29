import re

class Student:
    def __init__(self, name, email, grades=None):
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []
        
    def add_grade(self, grade):
        self.grades.append(grade)
        
    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade(): .2f}\n")
        
    def grades_tuple(self):
        return tuple(self.grades)
    
# Part 2
    
s1 = Student("Alice Johnson", "alice@example.com", [85, 90])
s2 = Student("Bob Smith", "bob@example.com", [78, 82])
s3 = Student("Charlie Brown", "charlie@example.com", [92, 88])

for s in (s1, s2, s3):
    s.add_grade(95)
    s.add_grade(87)
    
for s in (s1, s2, s3):
    s.display_info()
    
# Part 3
    
student_dict = {
    s1.email: s1,
    s2.email: s2,
    s3.email: s3
}

def get_student_by_email(email):
    student = student_dict.get(email)
    if student:
        return student
    else:
        print("Student not found.")
        
unique_grades = set()
for student in student_dict.values():
    unique_grades.update(student.grades)
    
print("Unique grades across all students:", unique_grades)

# Part 4

try:
    t = s1.grades_tuple()
    t[0] = 999
except TypeError:
    print("Tuples are immutable - cannot modify!\n")
    
# Part 5
    
for s in (s1, s2, s3):
    s.grades.pop()
    
    print(f"First grade for {s.name}: {s.grades[0]}")
    print(f"Last grade for {s.name}: {s.grades[-1]}")
    print(f"Total grades for {s.name}: {len(s.grades)}\n")
    
# Part 6
    
def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.com$"
    return re.match(pattern, email) is not None

print("Email validation:")
for s in (s1, s2, s3):
    print(s.email, "Valid?" , is_valid_email(s.email))
    
count_above_90 = sum(
    grade > 90
    for s in (s1, s2, s3)
    for grade in s.grades
)

print("\nNumber of grades above 90:", count_above_90)