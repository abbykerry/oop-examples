#Many-to-many relationship example using students and courses
class Student:
    def __init__(self, name): #this is the constructor method for the Student class. It initializes the name and courses attributes of the student object.
        self.name = name
        self.courses = [] #this is the many-to-many relationship. One student can take many courses, and one course can have many students.


    def enroll(self, course):
        self.courses.append(course) #here, we are enrolling a student in a course. This is how we establish the relationship between the student and the courses.
        course.students.append(self) #here, we are adding the student to the course's list of students. This is how we establish the relationship between the course and the students.
        #we are using students and not student because we are adding the student to the course's list of students, which is a list of student objects. 
        # We are using self because we are referring to the current student object that is being enrolled in the course.
class Course:
    def __init__(self, name):
        self.name = name
        self.students = [] #this is the many-to-many relationship. One course can have many students, and one student can take many courses.
#accessing the courses of a student and the students of a course

student1 = Student("Alice")
student2 = Student("Bob")
course1 = Course("Math") #here, we are creating a course object for the Math course. This is how we can create a course that students can enroll in.
course2 = Course("Science")
student1.enroll(course1) #here, we are enrolling student1 in course1. This is how we can enroll a student in a course using the many-to-many relationship. We are using the enroll method of the Student class to establish the relationship between the student and the course.
student1.enroll(course2)
student2.enroll(course1)
print(f"{student1.name} is enrolled in the following courses:")
for course in student1.courses: #this will loop through the courses of the student and print their names.
    print(course.name)  #this will print the names of the courses that the student is enrolled in. This is how we can access the courses of a student using the many-to-many relationship.
print(f"{course1.name} has the following students:")
for student in course1.students: #this will loop through the students of the course and print their names.
    print(student.name)  #this will print the names of the students that are enrolled in the course. This is how we can access the students of a course using the many-to-many relationship.


#DB diagram for the many-to-many relationship between students and courses
#A DB diagram is a visual representation of the relationships between different entities in a database. 
# In this case, we have two entities: Student and Course. The relationship between them is many-to-many, 
# which means that one student can take many courses, and one course can have many students. 
# We can represent this relationship in a DB diagram using a diamond shape to indicate the many-to-many relationship, and we can use lines to connect the Student and Course entities to the diamond shape. We can also include the attributes of each entity in the diagram, such as the name of the student and the name of the course.

#Instead of storing lists directly, we can introduce an intermediary class (Enrollment) to track relationships and store additional data, such as enrollment dates.

from datetime import datetime

class Student:
    def __init__(self, name):
        self.name = name

    def enroll_in_course(self, course):
        Enrollment(self, course)  # Creates a new relationship instance

    def courses(self):
        return [enrollment.course for enrollment in Enrollment.all if enrollment.student == self]

class Course:
    def __init__(self, title):
        self.title = title

    def students(self):
        return [enrollment.student for enrollment in Enrollment.all if enrollment.course == self]

class Enrollment:
    all = []  # Stores all enrollment relationships

    def __init__(self, student, course):
        self.student = student
        self.course = course
        self.enrollment_date = datetime.now()
        Enrollment.all.append(self)

# Create students and courses
student1 = Student("Alice")
student2 = Student("Bob")

course1 = Course("Math 101")
course2 = Course("History 201")

# Enroll students in courses
student1.enroll_in_course(course1)
student1.enroll_in_course(course2)
student2.enroll_in_course(course1)

# Checking enrollments
print(f"{student1.name} is enrolled in: {[course.title for course in student1.courses()]}")
# Output: Alice is enrolled in: ['Math 101', 'History 201']

print(f"{course1.title} has students: {[student.name for student in course1.students()]}")
# Output: Math 101 has students: ['Alice', 'Bob']

# Checking the enrollment date
print(f"{student1.name} enrolled in {course1.title} on {Enrollment.all[0].enrollment_date}")
# Output: Alice enrolled in Math 101 on 2023-05-02 08:39:57