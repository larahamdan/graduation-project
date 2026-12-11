"""CareerPath AI - Python Lessons 2 to 5."""

def add_remaining_python_lessons(courses):
    course = courses.get("Python")

    if not course or len(course.get("lessons", [])) < 5:
        raise ValueError("Python course must have five lessons")

    # =============================
    # LESSON 2
    # =============================
    lesson = course["lessons"][1]

    lesson["notes"] = """
LESSON 2: CONDITIONS, LOOPS, AND FUNCTIONS

LEARNING OBJECTIVES
- Make decisions using conditions.
- Repeat operations using loops.
- Create functions with parameters.
- Return values from functions.

1. CONDITIONAL STATEMENTS

Programs often need to make decisions.

Python uses if, elif, and else statements.

Example:

score = 85

if score >= 70:
    print("Passed")
else:
    print("Try again")

Python evaluates the condition and executes
the corresponding indented block.

2. COMPARISON OPERATORS

== Equal to
!= Not equal to
> Greater than
< Less than
>= Greater than or equal to
<= Less than or equal to

Remember:
= assigns a value.
== compares two values.

3. LOGICAL OPERATORS

Use and when both conditions must be true.
Use or when at least one must be true.
Use not to reverse a Boolean condition.

Example:

lessons = 3
score = 80

if lessons >= 3 and score >= 70:
    print("Next lessons unlocked")

4. FOR LOOPS

A for loop repeats code for each item
in a collection.

skills = ["Python", "SQL", "Git"]

for skill in skills:
    print(skill)

The range() function generates numbers.

for number in range(1, 4):
    print(number)

Output:
1
2
3

5. WHILE LOOPS

A while loop repeats while its condition
remains true.

number = 1

while number <= 5:
    print(number)
    number += 1

Always provide a stopping condition to
avoid an infinite loop.

6. BREAK AND CONTINUE

break exits a loop immediately.

continue skips to the next iteration.

7. FUNCTIONS

Functions are reusable blocks of code.

def greet(name):
    print(f"Hello, {name}!")

greet("Olivia")

8. PARAMETERS AND RETURN VALUES

Functions can accept arguments and return results.

def calculate_hours(hours, days):
    return hours * days

total = calculate_hours(2, 5)

print(total)

Output:
10

9. COMMON ERRORS

- Missing colons.
- Incorrect indentation.
- Infinite while loops.
- Confusing = and ==.
- Forgetting to call a function.
- Confusing print() and return.

LESSON SUMMARY

Conditions control decisions.
Loops repeat operations.
Functions organize reusable code.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1: Exam result

def check_result(score):
    if score >= 70:
        return "Passed"
    return "Failed"

print(check_result(85))
print(check_result(60))

Expected:
Passed
Failed""",

        """EXAMPLE 2: Display skills

skills = ["Python", "SQL", "Git"]

for number, skill in enumerate(skills, 1):
    print(number, skill)

Expected:
1 Python
2 SQL
3 Git""",

        """EXAMPLE 3: Calculate progress

def progress(completed, total):
    if total == 0:
        return 0
    return completed / total * 100

print(progress(3, 5))

Expected:
60.0"""
    ]

    lesson["exercises"] = [
        "Create an if-else program that checks whether a score is at least 70.",
        "Write a for loop that displays five programming skills.",
        "Write a while loop that counts down from 5 to 1.",
        "Create a function that calculates weekly study hours.",
        "Create a function that unlocks lessons only when three lessons are completed and the score is at least 70."
    ]

    lesson["video_url"] = None

    # =============================
    # LESSON 3
    # =============================
    lesson = course["lessons"][2]

    lesson["notes"] = """
LESSON 3: PYTHON DATA STRUCTURES

LEARNING OBJECTIVES
- Understand lists, tuples, sets, and dictionaries.
- Store and retrieve collections of data.
- Modify lists and dictionaries.
- Choose appropriate data structures.

1. INTRODUCTION

Data structures organize information so
a program can store and process it efficiently.

Python provides several built-in structures.

2. LISTS

Lists are ordered, changeable collections.

skills = ["Python", "SQL", "Git"]

print(skills[0])

Output:
Python

Indexes start at zero.

Add an item:

skills.append("Docker")

Remove an item:

skills.remove("SQL")

Find the number of items:

print(len(skills))

Lists allow duplicate values.

3. LIST SLICING

Slicing retrieves part of a sequence.

numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])

Output:
[20, 30, 40]

The ending index is excluded.

4. TUPLES

Tuples are ordered collections that cannot
be modified after creation.

coordinates = (10, 20)

print(coordinates[0])

Tuples are useful for collections of values
that should remain fixed.

5. SETS

Sets store unique values.

skills = {"Python", "SQL", "Python"}

print(skills)

Duplicate values are eliminated.

Add an item:

skills.add("Git")

Sets are useful for membership checks
and removing duplicates.

6. DICTIONARIES

Dictionaries store key-value pairs.

student = {
    "name": "Olivia",
    "major": "Computer Science",
    "career": "Backend Developer"
}

print(student["name"])

Output:
Olivia

Update a value:

student["career"] = "DevOps Engineer"

Add a new field:

student["hours"] = 10

7. DICTIONARY METHODS

Use get() to retrieve a value safely.

print(student.get("name"))

Use keys() to retrieve keys.
Use values() to retrieve values.
Use items() to retrieve key-value pairs.

for key, value in student.items():
    print(key, value)

8. NESTED STRUCTURES

Real applications often combine collections.

students = [
    {"name": "Olivia", "score": 85},
    {"name": "Alex", "score": 70}
]

for student in students:
    print(student["name"], student["score"])

9. CHOOSING A DATA STRUCTURE

List:
Ordered collection that may change.

Tuple:
Ordered collection that should stay fixed.

Set:
Unique values and membership checks.

Dictionary:
Information associated with named keys.

10. COMMON ERRORS

- Accessing an index that does not exist.
- Using a missing dictionary key.
- Trying to change a tuple.
- Confusing lists with dictionaries.
- Forgetting that sets do not preserve
  a useful index-based sequence.

LESSON SUMMARY

Data structures help programs manage
collections of information.

They are essential for databases, APIs,
data analysis, and software applications.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1: Student skills

skills = ["Python", "SQL"]

skills.append("FastAPI")

for skill in skills:
    print(skill)

Explanation:
The list stores skills and can be updated.""",

        """EXAMPLE 2: Student profile

student = {
    "name": "Olivia",
    "career": "Backend Developer",
    "weekly_hours": 10
}

print(student["career"])

Explanation:
A dictionary stores related information
using descriptive keys.""",

        """EXAMPLE 3: Remove duplicates

skills = [
    "Python", "SQL", "Python", "Git"
]

unique_skills = set(skills)

print(unique_skills)

Explanation:
A set eliminates duplicate entries.
Its display order is not guaranteed."""
    ]

    lesson["exercises"] = [
        "Create a list of five programming skills and print them using a loop.",
        "Add a new skill to a list and remove an existing skill.",
        "Create a dictionary containing a student's name, major, and target career.",
        "Create a set from a list containing duplicate skills and compare the results.",
        "Create a list of student dictionaries and print each student's name and career."
    ]

    lesson["video_url"] = None

    # =============================
    # LESSON 4
    # =============================
    lesson = course["lessons"][3]

    lesson["notes"] = """
LESSON 4: OBJECT-ORIENTED PROGRAMMING

LEARNING OBJECTIVES
- Explain classes and objects.
- Create Python classes.
- Understand attributes and methods.
- Use constructors and inheritance.

1. WHAT IS OBJECT-ORIENTED PROGRAMMING?

Object-oriented programming, or OOP,
organizes software around objects.

An object combines data and behavior.

For example, a student object may contain:
- Name
- Major
- Career goal

It may also perform actions:
- Update career goal
- Display profile
- Calculate progress

2. CLASSES

A class defines the structure of objects.

class Student:
    pass

The class is a blueprint.

Create an object:

student = Student()

3. THE CONSTRUCTOR

The __init__ method initializes an object.

class Student:
    def __init__(self, name):
        self.name = name

student = Student("Olivia")

print(student.name)

Output:
Olivia

4. ATTRIBUTES

Attributes store information inside objects.

class Student:
    def __init__(self, name, major):
        self.name = name
        self.major = major

student = Student("Olivia", "Engineering")

Attributes can be accessed using dot notation.

print(student.major)

5. METHODS

Methods are functions defined inside classes.

class Student:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")

student = Student("Olivia")
student.introduce()

The self parameter refers to the current object.

6. RETURNING VALUES FROM METHODS

Methods can calculate and return results.

class Course:
    def __init__(self, completed, total):
        self.completed = completed
        self.total = total

    def progress(self):
        if self.total == 0:
            return 0
        return self.completed / self.total * 100

course = Course(3, 5)

print(course.progress())

Output:
60.0

7. INHERITANCE

Inheritance allows a class to reuse
behavior from another class.

class User:
    def greet(self):
        print("Welcome!")

class Student(User):
    pass

student = Student()
student.greet()

Student inherits the greet() method.

8. ENCAPSULATION

Encapsulation groups data and operations
inside an object.

Python uses naming conventions to indicate
internal implementation details.

A leading underscore suggests that an
attribute is intended for internal use.

9. POLYMORPHISM

Different objects can provide methods
with the same interface.

class PythonCourse:
    def start(self):
        print("Starting Python")

class SQLCourse:
    def start(self):
        print("Starting SQL")

Each object has its own start() behavior.

10. COMMON ERRORS

- Forgetting the self parameter.
- Confusing classes and objects.
- Calling instance methods incorrectly.
- Forgetting to initialize attributes.
- Overcomplicating simple programs.

LESSON SUMMARY

Classes define object structures.
Objects are instances of classes.
Attributes store data.
Methods define behavior.
Inheritance supports code reuse.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1: Student object

class Student:
    def __init__(self, name, career):
        self.name = name
        self.career = career

    def profile(self):
        return f"{self.name}: {self.career}"

student = Student("Olivia", "Developer")

print(student.profile())""",

        """EXAMPLE 2: Course progress

class Course:
    def __init__(self, title, completed):
        self.title = title
        self.completed = completed

    def show_progress(self):
        print(self.title, self.completed)

python = Course("Python", 3)

python.show_progress()""",

        """EXAMPLE 3: Inheritance

class User:
    def login(self):
        print("User logged in")

class Student(User):
    def study(self):
        print("Studying a lesson")

student = Student()

student.login()
student.study()"""
    ]

    lesson["exercises"] = [
        "Create a Student class containing name and major attributes.",
        "Add a method that displays the student's career goal.",
        "Create a Course class with title and total_lessons attributes.",
        "Add a method that calculates course completion percentage.",
        "Create an inheritance example using User as the parent class and Student as the child class."
    ]

    lesson["video_url"] = None

    # =============================
    # LESSON 5
    # =============================
    lesson = course["lessons"][4]

    lesson["notes"] = """
LESSON 5: BUILD A SMALL PYTHON PROJECT

LEARNING OBJECTIVES
- Plan a beginner Python application.
- Combine variables and data structures.
- Use functions and loops.
- Handle basic input errors.
- Test and improve a working program.

PROJECT: PERSONAL LEARNING TRACKER

In this project, you will create a
command-line program that manages
a student's learning tasks.

The program should let users:
1. View learning tasks.
2. Add a task.
3. Mark a task as completed.
4. View learning progress.
5. Exit the program.

1. PROJECT PLANNING

Before writing code, define the features.

A learning task needs:
- A title
- A completion status

A dictionary can represent one task.

task = {
    "title": "Study Python",
    "completed": False
}

A list can store multiple tasks.

tasks = []

2. ADDING TASKS

Create a function that adds tasks.

def add_task(tasks, title):
    tasks.append({
        "title": title,
        "completed": False
    })

3. DISPLAYING TASKS

def show_tasks(tasks):
    for number, task in enumerate(tasks, 1):
        status = "Done" if task["completed"] else "Pending"
        print(number, task["title"], status)

4. MARKING TASKS COMPLETE

def complete_task(tasks, number):
    index = number - 1

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        return True

    return False

The function checks whether the selected
task number is valid.

5. CALCULATING PROGRESS

def calculate_progress(tasks):
    if not tasks:
        return 0

    completed = sum(
        1 for task in tasks if task["completed"]
    )

    return completed / len(tasks) * 100

6. CREATING A MAIN MENU

A menu allows the user to select actions.

while True:
    print("1. View tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. View progress")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "5":
        break

The other menu options should call
the corresponding functions.

7. INPUT VALIDATION

Users may enter invalid information.

For example:

try:
    number = int(input("Task number: "))
except ValueError:
    print("Please enter a valid number")

Input validation prevents simple errors
from crashing the program.

8. TESTING

Test your application with:
- No tasks.
- One task.
- Several tasks.
- Invalid task numbers.
- Non-numeric input.
- All tasks completed.

9. PROJECT DOCUMENTATION

Write a README file explaining:
- What your application does.
- How to run it.
- What each menu option does.
- How progress is calculated.

10. OPTIONAL IMPROVEMENTS

If you want to extend the project:
- Save tasks to a JSON file.
- Load saved tasks at startup.
- Add task deadlines.
- Filter completed and pending tasks.
- Add unit tests.

LESSON SUMMARY

This project combines Python fundamentals
into a practical application.

You used variables, dictionaries, lists,
conditions, loops, and functions.

Completing a small project helps you
apply the concepts learned throughout
the Python course.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1: Add a task

tasks = []

def add_task(title):
    tasks.append({
        "title": title,
        "completed": False
    })

add_task("Learn Python")

print(tasks)""",

        """EXAMPLE 2: Calculate completion

tasks = [
    {"title": "Python", "completed": True},
    {"title": "SQL", "completed": False}
]

completed = sum(
    1 for task in tasks if task["completed"]
)

percentage = completed / len(tasks) * 100

print(percentage)

Expected:
50.0""",

        """EXAMPLE 3: Validate user input

try:
    number = int(input("Enter task number: "))
    print("Selected task:", number)
except ValueError:
    print("Invalid number")

Explanation:
try and except allow the application
to handle invalid numeric input."""
    ]

    lesson["exercises"] = [
        "Build a menu-driven learning tracker using lists, dictionaries, functions, and loops.",
        "Implement adding, displaying, and completing learning tasks.",
        "Calculate and display the percentage of completed tasks.",
        "Handle invalid task numbers and non-numeric input without crashing.",
        "Write a short README and test at least five different program scenarios."
    ]

    lesson["video_url"] = None
