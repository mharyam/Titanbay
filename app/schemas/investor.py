import uuid
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, EmailStr

InvestorType = Literal["Individual", "Institution", "Family Office"]


class InvestorCreate(BaseModel):
    name: str
    investor_type: InvestorType
    email: EmailStr


class InvestorResponse(BaseModel):
    id: uuid.UUID
    name: str
    investor_type: InvestorType
    email: str
    created_at: datetime

    model_config = {"from_attributes": True}
