from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.dependencies import get_current_user, require_roles
from backend.app.core.roles import UserRole
from backend.app.db import get_db
from backend.app.models.job import Job
from backend.app.models.candidate import Candidate
from backend.app.models.user import User
from backend.app.services.screening_service import ScreeningService
from backend.app.repositories.screening_repository import ScreeningRepository


router = APIRouter(
    prefix="/api/v1/jobs",
    tags=["Screening"],
    dependencies=[Depends(require_roles(UserRole.RECRUITER))],
)


@router.post("/{job_id}/candidates/{candidate_id}/screen")
def screen_candidate(
    job_id: int,
    candidate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    job = (
        db.query(Job)
        .filter(Job.id == job_id, Job.owner_id == current_user.id)
        .first()
    )
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found.")

    candidate = (
        db.query(Candidate)
        .filter(Candidate.id == candidate_id, Candidate.job_id == job.id)
        .first()
    )
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found.")

    service = ScreeningService(ScreeningRepository())
    return service.screen_candidate(db, job=job, candidate=candidate)
