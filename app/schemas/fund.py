import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, field_validator

FundStatus = Literal["Fundraising", "Investing", "Closed"]


class FundCreate(BaseModel):
    name: str
    vintage_year: int
    target_size_usd: Decimal
    status: FundStatus

    @field_validator("target_size_usd")
    @classmethod
    def must_be_positive(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("target_size_usd must be positive")
        return v


class FundUpdate(FundCreate):
    id: uuid.UUID


class FundResponse(BaseModel):
    id: uuid.UUID
    name: str
    vintage_year: int
    target_size_usd: Decimal
    status: FundStatus
    created_at: datetime

    model_config = {"from_attributes": True}
