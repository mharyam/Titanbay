import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import fund_repo, investor_repo, investment_repo
from app.schemas.investment import InvestmentCreate
from app.models.investment import Investment


def list_investments(db: Session, fund_id: uuid.UUID) -> list[Investment]:
    if not fund_repo.get_by_id(db, fund_id):
        raise HTTPException(status_code=404, detail="Fund not found")
    return investment_repo.get_by_fund(db, fund_id)


def create_investment(
    db: Session, fund_id: uuid.UUID, payload: InvestmentCreate
) -> Investment:
    if not fund_repo.get_by_id(db, fund_id):
        raise HTTPException(status_code=404, detail="Fund not found")
    if not investor_repo.get_by_id(db, payload.investor_id):
        raise HTTPException(status_code=404, detail="Investor not found")
    return investment_repo.create(db, fund_id, payload)
