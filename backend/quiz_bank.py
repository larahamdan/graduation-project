
# CareerPath AI - Quiz Question Bank
# Correct answers remain on the backend.

QUIZ_BANK = {
    "Python": {
        1: [
            {
                "id": 1,
                "question": "Which symbol is used to assign a value in Python?",
                "options": ["=", "==", ":", "!="],
                "answer": 0
            },
            {
                "id": 2,
                "question": "Which data type represents whole numbers?",
                "options": ["str", "float", "int", "bool"],
                "answer": 2
            },
            {
                "id": 3,
                "question": "What does the len() function return?",
                "options": [
                    "The type of an object",
                    "The length of an object",
                    "The largest value",
                    "The object converted to text"
                ],
                "answer": 1
            },
            {
                "id": 4,
                "question": "Which keyword begins a conditional statement?",
                "options": ["for", "def", "if", "while"],
                "answer": 2
            },
            {
                "id": 5,
                "question": "Which loop is commonly used to iterate over a list?",
                "options": ["try", "for", "def", "import"],
                "answer": 1
            },
            {
                "id": 6,
                "question": "What does '==' check in Python?",
                "options": [
                    "Value equality",
                    "Variable assignment",
                    "String concatenation",
                    "Type conversion"
                ],
                "answer": 0
            },
            {
                "id": 7,
                "question": "Which keyword defines a function?",
                "options": ["func", "function", "define", "def"],
                "answer": 3
            },
            {
                "id": 8,
                "question": "Which collection uses square brackets?",
                "options": ["Dictionary", "List", "Set", "Tuple"],
                "answer": 1
            },
            {
                "id": 9,
                "question": "What is the result of 2 + 3 * 4?",
                "options": ["20", "24", "14", "9"],
                "answer": 2
            },
            {
                "id": 10,
                "question": "Which function displays output in the terminal?",
                "options": ["input()", "print()", "open()", "range()"],
                "answer": 1
            }
        ]
    }
}



# Add checkpoint questions for the other skill courses.
# Questions are generated from approved introductory course topics.
from lesson_content_all_skills import COURSE_GUIDES
import random


def populate_other_course_quizzes(bank):
    for skill, topics in COURSE_GUIDES.items():
        if skill in bank:
            continue

        if len(topics) < 5:
            continue

        questions = []
        titles = [topic[0] for topic in topics]

        # Two questions for each of the first three lessons.
        for index in range(3):
            title, explanation, example, task = topics[index]

            distractors = [
                name for name in titles if name != title
            ][:3]

            options = [title] + distractors

            rng = random.Random(
                sum(ord(char) for char in skill) + index
            )
            rng.shuffle(options)

            questions.append({
                "id": len(questions) + 1,
                "question": (
                    "Which lesson topic best matches this "
                    "description? " +
                    explanation.split(". ")[0].strip() + "."
                ),
                "options": options,
                "answer": options.index(title)
            })

            # Identify the topic associated with a practical task.
            other_titles = [
                name for name in titles if name != title
            ][:3]

            options = [title] + other_titles
            rng.shuffle(options)

            questions.append({
                "id": len(questions) + 1,
                "question": (
                    "Which topic would help you complete "
                    "this task? " + task
                ),
                "options": options,
                "answer": options.index(title)
            })

        bank[skill] = {1: questions}


populate_other_course_quizzes(QUIZ_BANK)



# Final exams use assessment number 2.
# Answer keys remain on the backend.
def populate_final_exam_questions(bank):
    import random
    from lesson_content_all_skills import COURSE_GUIDES

    # Specific final questions for Python.
    bank["Python"][2] = [
        {
            "id": 1,
            "question": "What does return do inside a Python function?",
            "options": [
                "Stops Python entirely",
                "Sends a result back to the caller",
                "Imports another module",
                "Creates a loop"
            ],
            "answer": 1
        },
        {
            "id": 2,
            "question": "Which keyword handles an exception?",
            "options": ["except", "print", "for", "class"],
            "answer": 0
        },
        {
            "id": 3,
            "question": "Which collection stores key-value pairs?",
            "options": ["tuple", "set", "dictionary", "list"],
            "answer": 2
        },
        {
            "id": 4,
            "question": "What is the purpose of a Python module?",
            "options": [
                "To store reusable code",
                "To delete variables",
                "To replace all functions",
                "To prevent imports"
            ],
            "answer": 0
        },
        {
            "id": 5,
            "question": "Which statement imports a module?",
            "options": [
                "include math",
                "using math",
                "load math",
                "import math"
            ],
            "answer": 3
        }
    ]

    for skill, topics in COURSE_GUIDES.items():
        if skill == "Python" or len(topics) < 5:
            continue

        titles = [topic[0] for topic in topics]
        questions = []

        for index in (3, 4):
            title, explanation, example, task = topics[index]

            alternatives = [
                other for other in titles if other != title
            ][:3]

            for number, prompt in enumerate((
                "Which topic matches this description? "
                + explanation.split(". ")[0].strip() + ".",
                "Which topic would help with this task? "
                + task
            )):
                options = [title] + alternatives
                rng = random.Random(
                    sum(map(ord, skill)) + index * 7 + number
                )
                rng.shuffle(options)

                questions.append({
                    "id": len(questions) + 1,
                    "question": prompt,
                    "options": options,
                    "answer": options.index(title)
                })

        bank.setdefault(skill, {})[2] = questions


populate_final_exam_questions(QUIZ_BANK)


def get_quiz_questions(skill_name, checkpoint_number):
    """Return questions without exposing correct answers."""

    questions = QUIZ_BANK.get(skill_name, {}).get(
        checkpoint_number
    )

    if questions is None:
        return None

    return [
        {
            "id": question["id"],
            "question": question["question"],
            "options": question["options"]
        }
        for question in questions
    ]


def grade_quiz(skill_name, checkpoint_number, answers):
    """Grade answers on the backend."""

    questions = QUIZ_BANK.get(skill_name, {}).get(
        checkpoint_number
    )

    if questions is None:
        return None

    if len(answers) != len(questions):
        raise ValueError(
            "Please answer every question before submitting"
        )

    correct = 0

    for question, selected_answer in zip(
        questions, answers
    ):
        if (
            isinstance(selected_answer, int)
            and not isinstance(selected_answer, bool)
            and selected_answer == question["answer"]
        ):
            correct += 1

    score = round(
        (correct / len(questions)) * 100
    )

    return {
        "correct_answers": correct,
        "total_questions": len(questions),
        "score": score,
        "passed": score >= 70
    }

