
# ==========================================
# CareerPath AI - Learning Hub
# ==========================================

# Flexible learning system supporting:
# - Unlimited lessons per course
# - Multiple checkpoint exams
# - Final exams
# - Different course lengths
# - Future expansion

from learning_roadmap import SKILL_LEARNING_PLANS


PASSING_SCORE = 70


# ==========================================
# 1. COURSE CONTENT
# ==========================================

# The existing roadmap topics provide an initial
# outline. Detailed lessons will be added separately.

COURSE_CONTENT = {}

for skill, plan in SKILL_LEARNING_PLANS.items():

    lessons = []

    for number, topic in enumerate(plan["topics"], start=1):

        lessons.append({
            "id": number,
            "title": topic,
            "notes": "",
            "video_url": None,
            "examples": [],
            "exercises": []
        })

    COURSE_CONTENT[skill] = {
        "title": f"{skill} Course",
        "skill": skill,
        "estimated_hours": plan["estimated_hours"],
        "lessons": lessons,
        "checkpoints": [],
        "final_exam": None
    }


# ==========================================
# 2. CREATE CHECKPOINTS
# ==========================================

def create_checkpoints(lesson_count, interval=3):
    """
    Create a checkpoint after every group
    of lessons except the final group,
    which is assessed by the final exam.
    """

    if interval < 1:
        raise ValueError("Interval must be positive")

    checkpoints = []

    checkpoint_number = 1

    for lesson_number in range(
        interval,
        lesson_count,
        interval
    ):

        checkpoints.append({
            "id": checkpoint_number,
            "title": f"Checkpoint Exam {checkpoint_number}",
            "after_lesson": lesson_number,
            "passing_score": PASSING_SCORE,
            "questions": []
        })

        checkpoint_number += 1

    return checkpoints


# ==========================================
# 3. PREPARE COURSE STRUCTURES
# ==========================================

def prepare_courses():

    for course in COURSE_CONTENT.values():

        lesson_count = len(course["lessons"])

        course["checkpoints"] = create_checkpoints(
            lesson_count,
            interval=3
        )

        course["final_exam"] = {
            "title": "Final Course Exam",
            "after_lesson": lesson_count,
            "passing_score": PASSING_SCORE,
            "questions": []
        }


prepare_courses()


# ==========================================
# 4. LIST AVAILABLE COURSES
# ==========================================

def get_available_courses():

    return [
        {
            "skill": course["skill"],
            "title": course["title"],
            "lesson_count": len(course["lessons"]),
            "checkpoint_count": len(course["checkpoints"]),
            "estimated_hours": course["estimated_hours"]
        }
        for course in COURSE_CONTENT.values()
    ]


# ==========================================
# 5. GET A COMPLETE COURSE
# ==========================================

def get_course(skill_name):

    return COURSE_CONTENT.get(skill_name)


# ==========================================
# 6. GET A SPECIFIC LESSON
# ==========================================

def get_lesson(skill_name, lesson_number):

    course = get_course(skill_name)

    if course is None:
        return None

    for lesson in course["lessons"]:

        if lesson["id"] == lesson_number:
            return lesson

    return None


# ==========================================
# 7. ADD NEW LESSONS
# ==========================================

def add_lesson(
    skill_name,
    title,
    notes="",
    video_url=None,
    examples=None,
    exercises=None
):
    """
    Add a lesson to an existing course.
    The number of lessons is not fixed.
    """

    course = get_course(skill_name)

    if course is None:
        raise ValueError("Course not found")

    lesson_number = len(course["lessons"]) + 1

    new_lesson = {
        "id": lesson_number,
        "title": title,
        "notes": notes,
        "video_url": video_url,
        "examples": examples or [],
        "exercises": exercises or []
    }

    course["lessons"].append(new_lesson)

    # Recalculate checkpoints.
    course["checkpoints"] = create_checkpoints(
        len(course["lessons"]),
        interval=3
    )

    # Update final exam position.
    course["final_exam"]["after_lesson"] = len(
        course["lessons"]
    )

    return new_lesson


# ==========================================
# 8. GET COURSE STRUCTURE
# ==========================================

def get_course_structure(skill_name):

    course = get_course(skill_name)

    if course is None:
        return None

    sequence = []

    checkpoints_by_lesson = {
        checkpoint["after_lesson"]: checkpoint
        for checkpoint in course["checkpoints"]
    }

    for lesson in course["lessons"]:

        sequence.append({
            "type": "lesson",
            "id": lesson["id"],
            "title": lesson["title"]
        })

        checkpoint = checkpoints_by_lesson.get(lesson["id"])

        if checkpoint:
            sequence.append({
                "type": "checkpoint",
                "id": checkpoint["id"],
                "title": checkpoint["title"],
                "passing_score": checkpoint["passing_score"]
            })

    sequence.append({
        "type": "final_exam",
        "title": course["final_exam"]["title"],
        "passing_score": PASSING_SCORE
    })

    return sequence


# Add the first fully written Python lesson.
from lesson_content_python import add_python_lesson_one
add_python_lesson_one(COURSE_CONTENT)

# Load Python Lesson 2 educational content.
from lesson_content_python_2 import add_python_lesson_two
add_python_lesson_two(COURSE_CONTENT)
# Add educational content for Python Lessons 2-5.
from lesson_content_python_remaining import add_remaining_python_lessons
add_remaining_python_lessons(COURSE_CONTENT)

# Load study materials for SQL, FastAPI, Git, Docker, and HTML.
from lesson_content_all_skills import add_all_skill_lessons
add_all_skill_lessons(COURSE_CONTENT)
