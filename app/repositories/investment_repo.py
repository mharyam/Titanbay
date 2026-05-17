import uuid
from sqlalchemy.orm import Session
from app.models.investment import Investment
from app.schemas.investment import InvestmentCreate


def get_by_fund(db: Session, fund_id: uuid.UUID) -> list[Investment]:
    return db.query(Investment).filter(Investment.fund_id == fund_id).all()


def create(db: Session, fund_id: uuid.UUID, payload: InvestmentCreate) -> Investment:
    investment = Investment(fund_id=fund_id, **payload.model_dump())
    db.add(investment)
    db.commit()
    db.refresh(investment)
    return investment
