import uuid
from datetime import date
from decimal import Decimal
from sqlalchemy import Numeric, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Investment(Base):
    __tablename__ = "investments"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    investor_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("investors.id"), nullable=False
    )
    fund_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("funds.id"), nullable=False)
    amount_usd: Mapped[Decimal] = mapped_column(Numeric(20, 4), nullable=False)
    investment_date: Mapped[date] = mapped_column(Date, nullable=False)
