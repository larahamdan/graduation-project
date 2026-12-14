from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from auth import get_current_user
from database import get_db
from models import User


router = APIRouter(prefix="/admin", tags=["Administration"])


def require_admin(
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_admin:
        raise HTTPException(
            status_code=403,
            detail="Administrator access required"
        )

    return current_user


@router.get("/me")
def admin_profile(
    admin: User = Depends(require_admin)
):
    return {
        "id": admin.id,
        "full_name": admin.full_name,
        "email": admin.email,
        "is_admin": True
    }


@router.get("/users")
def list_registered_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    users = db.scalars(
        select(User).order_by(User.id.asc())
    ).all()

    return {
        "total": len(users),
        "users": [
            {
                "id": user.id,
                "full_name": user.full_name,
                "email": user.email,
                "created_at": (
                    user.created_at.isoformat()
                    if user.created_at
                    else None
                ),
                "is_admin": bool(user.is_admin)
            }
            for user in users
        ]
    }
