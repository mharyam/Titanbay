import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import fund_repo
from app.schemas.fund import FundCreate, FundUpdate
from app.models.fund import Fund


def list_funds(db: Session) -> list[Fund]:
    return fund_repo.get_all(db)


def get_fund(db: Session, fund_id: uuid.UUID) -> Fund:
    fund = fund_repo.get_by_id(db, fund_id)
    if not fund:
        raise HTTPException(status_code=404, detail="Fund not found")
    return fund


def create_fund(db: Session, payload: FundCreate) -> Fund:
    return fund_repo.create(db, payload)


def update_fund(db: Session, payload: FundUpdate) -> Fund:
    fund = fund_repo.get_by_id(db, payload.id)
    if not fund:
        raise HTTPException(status_code=404, detail="Fund not found")
    return fund_repo.update(db, fund, payload)
