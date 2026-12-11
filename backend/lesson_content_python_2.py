"""CareerPath AI - Python Lesson 2 educational content."""


def add_python_lesson_two(courses):
    course = courses.get("Python")

    if not course or len(course.get("lessons", [])) < 2:
        return

    lesson = course["lessons"][1]

    lesson["notes"] = """
CONDITIONS, LOOPS, AND FUNCTIONS

LEARNING OBJECTIVES

By the end of this lesson, you should be able to:
1. Use if, elif, and else to make decisions.
2. Compare values using comparison operators.
3. Combine conditions using logical operators.
4. Repeat instructions using for and while loops.
5. Create reusable functions with def.
6. Pass arguments to functions and return results.


1. CONDITIONAL STATEMENTS

Programs often need to make decisions.

For example, CareerPath AI may check whether a student
has achieved the required checkpoint score.

Python uses if statements to execute code only when
a condition is true.

Example:

score = 80

if score >= 70:
    print("Checkpoint passed!")

Since 80 is greater than 70, the message is displayed.

The statement inside the if block must be indented.


2. IF, ELIF, AND ELSE

Sometimes a program needs to evaluate several options.

Example:

score = 65

if score >= 70:
    print("Passed")
elif score >= 50:
    print("Review recommended")
else:
    print("Additional practice required")

Python checks the conditions in order.

The first matching branch is executed.

The else block runs when none of the earlier
conditions are true.


3. COMPARISON OPERATORS

Python supports these comparison operators:

==  Equal to
!=  Not equal to
>   Greater than
<   Less than
>=  Greater than or equal to
<=  Less than or equal to

Examples:

age = 20

print(age >= 18)
print(age == 21)
print(age != 15)

Each comparison produces a Boolean value:
True or False.

Be careful:

= assigns a value.
== compares two values.


4. LOGICAL OPERATORS

Logical operators combine conditions.

AND:
Both conditions must be true.

OR:
At least one condition must be true.

NOT:
Reverses a Boolean condition.

Example:

completed_lessons = 3
score = 85

if completed_lessons >= 3 and score >= 70:
    print("Next lessons unlocked")

Both requirements must be satisfied.


5. FOR LOOPS

A for loop repeats code for each item in a sequence.

Example:

skills = ["Python", "SQL", "Git"]

for skill in skills:
    print(skill)

Output:

Python
SQL
Git

You can also use range() to repeat a task
a specific number of times.

Example:

for number in range(1, 4):
    print("Lesson", number)

This displays Lesson 1, Lesson 2, and Lesson 3.

The end value in range() is not included.


6. WHILE LOOPS

A while loop continues executing while its
condition remains true.

Example:

lesson = 1

while lesson <= 3:
    print("Studying lesson", lesson)
    lesson += 1

The variable increases after each iteration.

Without an appropriate stopping condition,
a while loop may continue indefinitely.


7. BREAK AND CONTINUE

The break statement exits a loop.

Example:

for number in range(1, 6):
    if number == 4:
        break
    print(number)

Output:

1
2
3

The continue statement skips the remainder
of the current iteration.

Example:

for number in range(1, 5):
    if number == 2:
        continue
    print(number)

Output:

1
3
4


8. INTRODUCTION TO FUNCTIONS

A function is a reusable block of code.

Functions help make programs easier to read,
maintain, and test.

Python uses the def keyword to define a function.

Example:

def greet_student():
    print("Welcome to CareerPath AI!")

greet_student()

The function's code runs when it is called.


9. FUNCTION PARAMETERS AND ARGUMENTS

Functions can accept values called arguments.

Example:

def greet_student(name):
    print(f"Welcome, {name}!")

greet_student("Olivia")

Here, name is the parameter and "Olivia"
is the argument passed to the function.


10. RETURNING RESULTS

The return keyword sends a result back
to the code that called the function.

Example:

def calculate_hours(hours_per_day, days):
    return hours_per_day * days

weekly_hours = calculate_hours(2, 5)

print(weekly_hours)

Output:

10

Returning a result makes the function more
flexible than printing it directly.


11. COMMON BEGINNER MISTAKES

- Forgetting the colon after if, for, while, or def.
- Incorrect indentation.
- Using = instead of == in a comparison.
- Creating a while loop that never stops.
- Forgetting to call a function.
- Confusing print() with return.
- Forgetting that range() excludes its end value.


12. LESSON SUMMARY

You learned how to write programs that make decisions,
repeat operations, and organize code into functions.

Conditions, loops, and functions are fundamental
building blocks of Python applications.

In the next lesson, you will learn about data structures
for storing and organizing information.
""".strip()

    lesson["examples"] = [
        """EXAMPLE 1 - Checkpoint result

def check_checkpoint(score):
    if score >= 70:
        return "Passed"
    return "Try again"

print(check_checkpoint(85))
print(check_checkpoint(55))

Expected output:
Passed
Try again

Explanation:
The function checks the exam score and returns
a result based on the passing requirement.""",

        """EXAMPLE 2 - Display course lessons

lessons = [
    "Python basics",
    "Conditions and loops",
    "Data structures"
]

for number, lesson_name in enumerate(lessons, start=1):
    print(f"Lesson {number}: {lesson_name}")

Explanation:
enumerate() provides both the position
and the value of each item.""",

        """EXAMPLE 3 - Calculate learning progress

def calculate_progress(completed, total):
    if total == 0:
        return 0

    return (completed / total) * 100

progress = calculate_progress(3, 5)

print(f"Progress: {progress:.1f}%")

Expected output:
Progress: 60.0%

Explanation:
The function calculates a percentage.
The zero check prevents division by zero."""
    ]

    lesson["exercises"] = [
        """EXERCISE 1 - Pass or fail

Create a variable called exam_score.

If exam_score is at least 70, print "Passed".
Otherwise, print "Try again".

Test your code with scores of 65 and 90.""",

        """EXERCISE 2 - Print career skills

Create a list containing five technical skills.

Write a for loop that prints each skill
on a separate line.

Challenge:
Display the lesson number beside each skill.""",

        """EXERCISE 3 - Countdown

Use a while loop to print:

5
4
3
2
1

Make sure your loop eventually stops.""",

        """EXERCISE 4 - Reusable function

Write a function named total_study_hours.

It should accept:
- hours_per_day
- days_per_week

Return the total number of weekly study hours.

Call the function with different values.""",

        """EXERCISE 5 - CareerPath AI challenge

Create a function called can_unlock.

It should receive:
- completed_lessons
- exam_score

Return True only when:
- at least 3 lessons are completed
- the exam score is at least 70

Test the function with both passing
and failing combinations."""
    ]

    lesson["video_url"] = None
