import uuid
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import investment_service
from app.schemas.investment import InvestmentCreate, InvestmentResponse

router = APIRouter(tags=["investments"])


@router.get("/funds/{fund_id}/investments", response_model=list[InvestmentResponse])
def list_investments(fund_id: uuid.UUID, db: Session = Depends(get_db)):
    return investment_service.list_investments(db, fund_id)


@router.post(
    "/funds/{fund_id}/investments",
    response_model=InvestmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_investment(
    fund_id: uuid.UUID, payload: InvestmentCreate, db: Session = Depends(get_db)
):
    return investment_service.create_investment(db, fund_id, payload)
