import uuid
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, field_validator


class InvestmentCreate(BaseModel):
    investor_id: uuid.UUID
    amount_usd: Decimal
    investment_date: date

    @field_validator("amount_usd")
    @classmethod
    def must_be_positive(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("amount_usd must be positive")
        return v


class InvestmentResponse(BaseModel):
    id: uuid.UUID
    investor_id: uuid.UUID
    fund_id: uuid.UUID
    amount_usd: Decimal
    investment_date: date

    model_config = {"from_attributes": True}
