# There are two types of one-to-many relationships:

* * One-Way One-To-Many Relationship → The parent object knows about its children, but the child objects do not reference the parent.
* * Two-Way One-To-Many Relationship → Both the parent and child objects reference each other, allowing bidirectional navigation.


# Examples where many to many is used

How Are One-To-Many Relationships Used in the Workplace?

E-Commerce Platforms → A customer can place multiple orders, but each order belongs to only one customer.

Content Management Systems → A blog post can have many comments, but each comment belongs to one blog post.

Education Systems → A teacher teaches multiple students, but each student has only one assigned teacher

One-to-Many Relationship: A relationship where one object is associated with multiple other objects, but each child object is linked to only one parent.
Parent Object (One): The object that has multiple child objects.
Child Object (Many): The objects that reference the parent object.
Aggregation: A relationship where objects are associated but can exist independently.
Composition: A strong relationship where one object cannot exist without another.
Join Method: A method that connects and retrieves related objects dynamically.