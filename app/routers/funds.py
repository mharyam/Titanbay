import uuid
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import fund_service
from app.schemas.fund import FundCreate, FundUpdate, FundResponse

router = APIRouter(prefix="/funds", tags=["funds"])


@router.get("", response_model=list[FundResponse])
def list_funds(db: Session = Depends(get_db)):
    return fund_service.list_funds(db)


@router.post("", response_model=FundResponse, status_code=status.HTTP_201_CREATED)
def create_fund(payload: FundCreate, db: Session = Depends(get_db)):
    return fund_service.create_fund(db, payload)


@router.put("", response_model=FundResponse)
def update_fund(payload: FundUpdate, db: Session = Depends(get_db)):
    return fund_service.update_fund(db, payload)


@router.get("/{fund_id}", response_model=FundResponse)
def get_fund(fund_id: uuid.UUID, db: Session = Depends(get_db)):
    return fund_service.get_fund(db, fund_id)
