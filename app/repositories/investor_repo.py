import uuid
from sqlalchemy.orm import Session
from app.models.investor import Investor
from app.schemas.investor import InvestorCreate


def get_all(db: Session) -> list[Investor]:
    return db.query(Investor).all()


def get_by_id(db: Session, investor_id: uuid.UUID) -> Investor | None:
    return db.query(Investor).filter(Investor.id == investor_id).first()


def get_by_email(db: Session, email: str) -> Investor | None:
    return db.query(Investor).filter(Investor.email == email).first()


def create(db: Session, payload: InvestorCreate) -> Investor:
    investor = Investor(**payload.model_dump())
    db.add(investor)
    db.commit()
    db.refresh(investor)
    return investor
