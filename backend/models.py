from sqlalchemy import Column, Integer, String, JSON, DateTime, ForeignKey, Boolean

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
    Integer,
    ForeignKey("users.id"),
    nullable=True,
    unique=True
)
    name = Column(String(100), nullable=False)
    major = Column(String(100), nullable=False)
    skills = Column(JSON, nullable=False)
    target_role = Column(String(100), nullable=False)
    weekly_study_hours = Column(Integer, nullable=False)

    
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_admin = Column(Boolean, nullable=False, default=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


class CVAnalysis(Base):
    __tablename__ = "cv_analyses"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    filename = Column(String(255), nullable=False)

    skills = Column(JSON, nullable=False)
    education = Column(JSON, nullable=False)
    experience = Column(JSON, nullable=False)

    extracted_text = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


# ==========================================
# CAREERPATH AI - LEARNING HUB
# ==========================================

from sqlalchemy import Boolean, UniqueConstraint


class LessonProgress(Base):
    __tablename__ = "lesson_progress"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    skill_name = Column(String(100), nullable=False)
    lesson_number = Column(Integer, nullable=False)

    completed = Column(
        Boolean,
        nullable=False,
        default=False
    )

    completed_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "skill_name",
            "lesson_number",
            name="uq_user_skill_lesson"
        ),
    )


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    skill_name = Column(String(100), nullable=False)

    checkpoint_number = Column(Integer, nullable=False)

    score = Column(Integer, nullable=False)
    total_questions = Column(Integer, nullable=False)

    passed = Column(Boolean, nullable=False)

    attempted_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


class CareerSuggestion(Base):
    __tablename__ = "career_suggestions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    career_name = Column(String(150), nullable=False)

    reason = Column(String(1000), nullable=True)

    status = Column(
        String(30),
        nullable=False,
        default="pending"
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
