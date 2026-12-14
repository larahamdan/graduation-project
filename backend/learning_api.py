
# CareerPath AI - Learning Hub API

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from auth import get_current_user
from database import get_db
from learning_hub import (
    get_available_courses,
    get_course,
    get_lesson,
    get_course_structure,
)
from models import User, LessonProgress, QuizAttempt
from quiz_bank import get_quiz_questions, grade_quiz
from pydantic import StrictInt



router = APIRouter(prefix="/learning", tags=["Learning Hub"])


class CompleteLessonRequest(BaseModel):
    lesson_number: int = Field(ge=1)


def get_passed_checkpoints(
    db: Session,
    user_id: int,
    skill_name: str
):
    attempts = db.scalars(
        select(QuizAttempt).where(
            QuizAttempt.user_id == user_id,
            QuizAttempt.skill_name == skill_name,
            QuizAttempt.passed.is_(True)
        )
    ).all()

    return {attempt.checkpoint_number for attempt in attempts}


def lesson_is_unlocked(
    lesson_number: int,
    course: dict,
    passed_checkpoints: set
):
    for checkpoint in course["checkpoints"]:
        if (
            lesson_number > checkpoint["after_lesson"]
            and checkpoint["id"] not in passed_checkpoints
        ):
            return False

    return True


@router.get("/courses")
def list_courses(
    current_user: User = Depends(get_current_user)
):
    return {"courses": get_available_courses()}


@router.get("/courses/{skill_name}")
def course_details(
    skill_name: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = get_course(skill_name)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    passed = get_passed_checkpoints(
        db, current_user.id, skill_name
    )

    completed_rows = db.scalars(
        select(LessonProgress).where(
            LessonProgress.user_id == current_user.id,
            LessonProgress.skill_name == skill_name,
            LessonProgress.completed.is_(True)
        )
    ).all()

    completed_numbers = {
        row.lesson_number for row in completed_rows
    }

    sequence = get_course_structure(skill_name)

    for item in sequence:
        if item["type"] == "lesson":
            number = item["id"]
            item["completed"] = number in completed_numbers
            item["unlocked"] = lesson_is_unlocked(
                number, course, passed
            )

        elif item["type"] == "checkpoint":
            item["passed"] = item["id"] in passed

        elif item["type"] == "final_exam":
            item["passed"] = 2 in passed

    return {
        "skill": skill_name,
        "title": course["title"],
        "estimated_hours": course["estimated_hours"],
        "sequence": sequence,
        "completed_lessons": len(completed_numbers),
        "total_lessons": len(course["lessons"]),
        "final_exam_passed": 2 in passed,
        "course_completed": (
            len(completed_numbers) == len(course["lessons"])
            and all(cp["id"] in passed for cp in course["checkpoints"])
            and 2 in passed
        )
    }


@router.get("/courses/{skill_name}/lessons/{lesson_number}")
def read_lesson(
    skill_name: str,
    lesson_number: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = get_course(skill_name)
    lesson = get_lesson(skill_name, lesson_number)

    if course is None or lesson is None:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found"
        )

    passed = get_passed_checkpoints(
        db, current_user.id, skill_name
    )

    if not lesson_is_unlocked(
        lesson_number, course, passed
    ):
        raise HTTPException(
            status_code=403,
            detail="Pass the previous checkpoint to unlock this lesson"
        )

    return lesson


@router.post("/courses/{skill_name}/complete")
def complete_lesson(
    skill_name: str,
    data: CompleteLessonRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = get_course(skill_name)
    lesson = get_lesson(skill_name, data.lesson_number)

    if course is None or lesson is None:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found"
        )

    passed = get_passed_checkpoints(
        db, current_user.id, skill_name
    )

    if not lesson_is_unlocked(
        data.lesson_number, course, passed
    ):
        raise HTTPException(
            status_code=403,
            detail="This lesson is locked"
        )

    progress = db.scalar(
        select(LessonProgress).where(
            LessonProgress.user_id == current_user.id,
            LessonProgress.skill_name == skill_name,
            LessonProgress.lesson_number == data.lesson_number
        )
    )

    if progress is None:
        progress = LessonProgress(
            user_id=current_user.id,
            skill_name=skill_name,
            lesson_number=data.lesson_number
        )
        db.add(progress)

    progress.completed = True
    progress.completed_at = datetime.now(timezone.utc)

    db.commit()

    return {
        "message": "Lesson completed successfully",
        "skill": skill_name,
        "lesson_number": data.lesson_number
    }


# ==========================================
# CHECKPOINT EXAM SYSTEM
# ==========================================

class QuizSubmission(BaseModel):
    answers: list[StrictInt] = Field(min_length=1)


def find_checkpoint(course, checkpoint_number):
    for checkpoint in course["checkpoints"]:
        if checkpoint["id"] == checkpoint_number:
            return checkpoint
    if checkpoint_number == 2 and course.get("final_exam"):
        final = course["final_exam"]
        return {
            "id": 2,
            "title": final["title"],
            "after_lesson": final["after_lesson"],
            "passing_score": final["passing_score"]
        }

    return None


def verify_exam_access(
    db, user_id, skill_name, checkpoint
):
    # Require all lessons before this checkpoint
    completed = set(
        db.scalars(
            select(LessonProgress.lesson_number).where(
                LessonProgress.user_id == user_id,
                LessonProgress.skill_name == skill_name,
                LessonProgress.completed.is_(True)
            )
        ).all()
    )

    required = set(
        range(1, checkpoint["after_lesson"] + 1)
    )

    if not required.issubset(completed):
        raise HTTPException(
            status_code=403,
            detail="Complete the required lessons first"
        )

    # Earlier checkpoint exams must also be passed.
    passed = get_passed_checkpoints(
        db, user_id, skill_name
    )

    if not all(
        number in passed
        for number in range(1, checkpoint["id"])
    ):
        raise HTTPException(
            status_code=403,
            detail="Pass the previous checkpoint first"
        )


@router.get(
    "/courses/{skill_name}/checkpoints/{checkpoint_number}"
)
def get_checkpoint_exam(
    skill_name: str,
    checkpoint_number: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = get_course(skill_name)

    if course is None:
        raise HTTPException(404, "Course not found")

    checkpoint = find_checkpoint(
        course, checkpoint_number
    )

    if checkpoint is None:
        raise HTTPException(404, "Checkpoint not found")

    questions = get_quiz_questions(
        skill_name, checkpoint_number
    )

    if not questions:
        raise HTTPException(
            404, "Exam questions are not available yet"
        )

    verify_exam_access(
        db, current_user.id, skill_name, checkpoint
    )

    return {
        "skill": skill_name,
        "checkpoint_number": checkpoint_number,
        "title": checkpoint["title"],
        "passing_score": checkpoint["passing_score"],
        "questions": questions
    }


@router.post(
    "/courses/{skill_name}/checkpoints/{checkpoint_number}/submit"
)
def submit_checkpoint_exam(
    skill_name: str,
    checkpoint_number: int,
    data: QuizSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = get_course(skill_name)

    if course is None:
        raise HTTPException(404, "Course not found")

    checkpoint = find_checkpoint(
        course, checkpoint_number
    )

    if checkpoint is None:
        raise HTTPException(404, "Checkpoint not found")

    questions = get_quiz_questions(
        skill_name, checkpoint_number
    )

    if not questions:
        raise HTTPException(
            404, "Exam questions are not available yet"
        )

    verify_exam_access(
        db, current_user.id, skill_name, checkpoint
    )

    # Validate every submitted answer.
    if len(data.answers) != len(questions):
        raise HTTPException(
            422, "Answer every exam question"
        )

    for question, answer in zip(questions, data.answers):
        if not 0 <= answer < len(question["options"]):
            raise HTTPException(
                422, "Invalid answer option"
            )

    result = grade_quiz(
        skill_name,
        checkpoint_number,
        data.answers
    )

    if result is None:
        raise HTTPException(404, "Exam not found")

    # Save the score in PostgreSQL.
    attempt = QuizAttempt(
        user_id=current_user.id,
        skill_name=skill_name,
        checkpoint_number=checkpoint_number,
        score=result["score"],
        total_questions=result["total_questions"],
        passed=result["passed"]
    )

    db.add(attempt)
    db.commit()

    return {
        "message": (
            "Congratulations! Next lessons unlocked."
            if result["passed"]
            else "Review the lessons and try again."
        ),
        "score": result["score"],
        "correct_answers": result["correct_answers"],
        "total_questions": result["total_questions"],
        "passed": result["passed"],
        "passing_score": checkpoint["passing_score"]
    }

