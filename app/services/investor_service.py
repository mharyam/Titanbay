from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import investor_repo
from app.schemas.investor import InvestorCreate
from app.models.investor import Investor


def list_investors(db: Session) -> list[Investor]:
    return investor_repo.get_all(db)


def create_investor(db: Session, payload: InvestorCreate) -> Investor:
    if investor_repo.get_by_email(db, payload.email):
        raise HTTPException(
            status_code=400,
            detail="An investor with this email already exists",
        )
    return investor_repo.create(db, payload)
