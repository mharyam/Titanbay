import uuid
from sqlalchemy.orm import Session
from app.models.fund import Fund
from app.schemas.fund import FundCreate, FundUpdate


def get_all(db: Session) -> list[Fund]:
    return db.query(Fund).all()


def get_by_id(db: Session, fund_id: uuid.UUID) -> Fund | None:
    return db.query(Fund).filter(Fund.id == fund_id).first()


def create(db: Session, payload: FundCreate) -> Fund:
    fund = Fund(**payload.model_dump())
    db.add(fund)
    db.commit()
    db.refresh(fund)
    return fund


def update(db: Session, fund: Fund, payload: FundUpdate) -> Fund:
    for field, value in payload.model_dump(exclude={"id"}).items():
        setattr(fund, field, value)
    db.commit()
    db.refresh(fund)
    return fund
