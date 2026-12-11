"""Educational content for CareerPath AI Python Lesson 1."""

def add_python_lesson_one(courses):
    course = courses.get("Python")

    if not course or not course.get("lessons"):
        return

    lesson = course["lessons"][0]

    lesson["notes"] = """
PYTHON SYNTAX AND VARIABLES

LEARNING OBJECTIVES

By the end of this lesson, you should be able to:
1. Explain what Python is used for.
2. Write and run simple Python statements.
3. Create variables and use common data types.
4. Display information using print().
5. Accept basic input from a user.

1. INTRODUCTION TO PYTHON

Python is a high-level programming language used in web
development, automation, data analysis, artificial
intelligence, and many other fields.

Python is popular because its syntax is readable and
requires relatively little code for common tasks.

Example:

print("Hello, world!")

The print() function displays information on the screen.

2. BASIC PYTHON SYNTAX

Python statements are usually written one per line.
Unlike many languages, Python uses indentation to
identify blocks of code.

Example:

if 5 > 3:
    print("Five is greater than three")

The indented print statement belongs to the if block.

Indentation is important. Incorrect indentation can
cause an IndentationError.

3. VARIABLES

A variable is a name that refers to a value.

Examples:

student_name = "Olivia"
student_age = 21
study_hours = 5.5

Python determines the type of each variable from the
value assigned to it.

Variable names:
- Can contain letters, numbers, and underscores.
- Cannot begin with a number.
- Are case-sensitive.
- Cannot be Python keywords.

Example:

career_goal = "Backend Developer"

This variable stores the student's career goal.

4. COMMON DATA TYPES

str: Text values.
Example: name = "Olivia"

int: Whole numbers.
Example: age = 21

float: Decimal numbers.
Example: hours = 3.5

bool: True or False values.
Example: enrolled = True

You can inspect a value's type using type().

Example:

age = 21
print(type(age))

5. DISPLAYING VARIABLES

The print() function can display several values.

Example:

name = "Olivia"
print("Student:", name)

You can also use f-strings:

print(f"Welcome, {name}!")

An f-string places a variable's value inside text.

6. GETTING USER INPUT

The input() function reads text entered by a user.

Example:

name = input("Enter your name: ")
print(f"Hello, {name}!")

Remember that input() returns a string.

To read a whole number, you can convert the input:

age = int(input("Enter your age: "))

The conversion will fail if the user enters text
that cannot be interpreted as an integer.

7. COMMON BEGINNER MISTAKES

- Forgetting quotation marks around strings.
- Using a variable before assigning a value.
- Writing Print() instead of print().
- Mixing up uppercase and lowercase names.
- Incorrect indentation.
- Assuming input() automatically returns a number.

8. LESSON SUMMARY

You learned how Python statements work, how to create
variables, how basic data types differ, and how to
display and read simple information.

These fundamentals are used throughout Python
programming and are essential for later lessons.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1: Student profile

name = "Olivia"
age = 21
career = "Backend Developer"

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Career goal: {career}")

Explanation:
The variables store profile information.
The f-strings insert their values into the output.""",

        """EXAMPLE 2: Weekly study time

hours_per_day = 2
study_days = 5

weekly_hours = hours_per_day * study_days

print(f"Weekly study hours: {weekly_hours}")

Expected output:
Weekly study hours: 10

Explanation:
The * operator multiplies the two numeric values.""",

        """EXAMPLE 3: Different data types

course = "Python"
lessons = 5
progress = 0.6
completed = False

print(type(course))
print(type(lessons))
print(type(progress))
print(type(completed))

Explanation:
The type() function shows the type of each value."""
    ]

    lesson["exercises"] = [
        """EXERCISE 1 — Personal introduction

Create three variables:
- your_name
- your_major
- your_target_career

Use print() and an f-string to display one sentence
containing all three values.""",

        """EXERCISE 2 — Calculate study hours

Create variables for the number of hours you study
each day and the number of days per week.

Calculate the total weekly study hours and print
the result.

Example input values:
hours_per_day = 3
days_per_week = 4

Expected result: 12 hours.""",

        """EXERCISE 3 — Fix the code

Find and correct the errors:

student = Olivia
Print(student)

Hint:
Check quotation marks and Python's case sensitivity.""",

        """EXERCISE 4 — Challenge

Ask the user to enter their name and career goal
using input().

Display:
Welcome [name]! Your goal is [career].

Use an f-string to build the sentence."""
    ]

    # Video resources will be added after verification.
    lesson["video_url"] = None
