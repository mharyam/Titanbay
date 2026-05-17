from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import investor_service
from app.schemas.investor import InvestorCreate, InvestorResponse

router = APIRouter(prefix="/investors", tags=["investors"])


@router.get("", response_model=list[InvestorResponse])
def list_investors(db: Session = Depends(get_db)):
    return investor_service.list_investors(db)


@router.post("", response_model=InvestorResponse, status_code=status.HTTP_201_CREATED)
def create_investor(payload: InvestorCreate, db: Session = Depends(get_db)):
    return investor_service.create_investor(db, payload)
