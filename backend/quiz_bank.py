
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

