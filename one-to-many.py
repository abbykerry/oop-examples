#Main agenda is discussing relationships in python.
#One-to-many relationship
#many-to-many relationship
#At the end I need each group to draw a DB diagram of their relationship of the objects discussed.
#use db.diagram to accomplish that


#one to many example using team and players
class Team:
    def __init__(self, name):
        self.name = name
        self.players = [] #this is the one to many relationship. One team has many players.

    def add_player(self, player):
        self.players.append(player) #here, we are adding a player to the team. This is how we establish the relationship between the team and the players.
class Player:
    def __init__(self, name):
        self.name = name
#accessing the players of a team
team1 = Team("Warriors")
player1 = Player("Stephen Curry")
player2 = Player("Klay Thompson")
team1.add_player(player1)
team1.add_player(player2)
print(f"{team1.name} has the following players:")
for player in team1.players: #this will loop through the players of the team and print their names.
    print(player.name)  #this will print the names of the players in the team. This is how we can access the players of a team using the one-to-many relationship.


#another example of one-to-many relationship is a library and books. A library can have many books, but a book can only belong to one library.
class Library:
    def __init__(self, name):
        self.name = name
        self.books = [] #this is the one to many relationship. One library has many books.
    def add_book(self, book):
        self.books.append(book) #here, we are adding a book to the library. This is how we establish the relationship between the library and the books.
class Book:
    def __init__(self, title):
        self.title = title
#accessing the books of a library
library1 = Library("City Library")
book1 = Book("The Great Gatsby")
book2 = Book("To Kill a Mockingbird")
library1.add_book(book1)
library1.add_book(book2)
print(f"{library1.name} has the following books:")
for book in library1.books: #this will loop through the books of the library and print their titles.
    print(book.title)  #this will print the titles of the books in the library. This is how we can access the books of a library using the one-to-many relationship.



#Business Problem: An e-commerce company needed a way to track customer orders, 
# ensuring each order contained multiple products but remained linked to a single customer.
class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = [] #this is the one to many relationship. One customer has many orders.

    def add_order(self, order):
        self.orders.append(order) #here, we are adding an order to the customer.
        #This is how we establish the relationship between the customer and the orders.
class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.products = [] #this is the one to many relationship. 
        #One order has many products.

    def add_product(self, product):
        self.products.append(product) #here, we are adding a product to the order. This is how we establish the relationship between the order and the products.
class Product:
    def __init__(self, name):
        self.name = name

#accessing the orders of a customer and the products of an order
customer1 = Customer("John Doe")
order1 = Order("ORD123")
product1 = Product("Laptop")
product2 = Product("Mouse")
order1.add_product(product1)
order1.add_product(product2)
customer1.add_order(order1)
print(f"{customer1.name} has the following orders:")
for order in customer1.orders: #this will loop through the orders of the customer and print their order IDs.
    print(f"Order ID: {order.order_id}")  #this will print the order IDs of the customer's orders. This is how we can access the orders of a customer using the one-to-many relationship.
    print("Products in this order:")
    for product in order.products: #this will loop through the products of the order and print their names.
        print(f"- {product.name}")  #this will print the names of the products in the order. This is how we can access the products of an order using the one-to-many relationship.


#another example of one to many is one teacher many student

class Student:
    all_students = []  # Tracks all student instances

    def __init__(self, name, age): #this is the constructor method for the Student class. It initializes the name, age, and teacher attributes of the student object. The teacher attribute is set to None initially, indicating that the student does not have a teacher assigned yet. The all_students list is used to keep track of all student instances created.
        self.name = name
        self.age = age
        self._teacher = None  # Protected attribute 
        Student.all_students.append(self) #this line adds the newly created student instance to the all_students list, allowing us to keep track of all students in the system. This is useful for methods that need to access all student instances, such as the students method in the Teacher class that returns a list of students assigned to a specific teacher.

    @property #this is a property decorator that allows us to access the teacher attribute of the student object. 
    #It returns the value of the _teacher attribute, which is the teacher assigned to the student.
    def teacher(self):
        return self._teacher

    @teacher.setter #this is a setter method for the teacher property. It allows us to set the teacher attribute of the student object.
    def teacher(self, value):
        if not isinstance(value, Teacher):
            raise TypeError("Teacher must be an instance of Teacher class")
        self._teacher = value #this block of code checks if the value being assigned to the teacher attribute is an instance of the Teacher class. 
        #if it is not, it raises a TypeError. If it is, it sets the _teacher attribute to the value provided, effectively assigning a teacher to the student. This is how we establish the relationship between the student and the teacher in a one-to-many relationship, where one teacher can have many students, but each student can only have one teacher.


class Teacher: #we are defining a Teacher class that will represent the teacher in our one-to-many relationship. 
    #The Teacher class has a name attribute and a students method that returns a list of students assigned to the teacher. 
    # The add_student method allows us to assign a student to the teacher, ensuring that the student is an instance of the Student class and setting
    def __init__(self, name):
        self.name = name

    def students(self):
        return [student for student in Student.all_students if student.teacher == self] #this method returns a list of students that are assigned to the teacher. 
    #It uses a list comprehension to iterate through all student instances in the Student.all_students list and 
    # checks if the teacher attribute of each student matches the current teacher instance (self). 
    # If it does, the student is included in the returned list.

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Student must be an instance of Student class")
        student.teacher = self  # Setting the teacher attribute in Student

# Creating a teacher
teacher1 = Teacher("Mr. Johnson")

# Creating students
student1 = Student("Alice", 15)
student2 = Student("Bob", 14)

# Assigning students to the teacher
teacher1.add_student(student1)
teacher1.add_student(student2)

# Checking the teacher's students
for student in teacher1.students():
    print(student.name)  

# Output:
# Alice
# Bob