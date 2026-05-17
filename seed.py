"""Run with: python seed.py"""

import os
from datetime import date
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models.fund import Fund
from app.models.investor import Investor
from app.models.investment import Investment

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])
Base.metadata.create_all(bind=engine)
Session = sessionmaker(bind=engine)


def seed():
    db = Session()
    try:
        if db.query(Fund).first():
            print("Database already seeded, skipping.")
            return

        fund1 = Fund(
            name="Titanbay Growth Fund I",
            vintage_year=2022,
            target_size_usd=250_000_000,
            status="Investing",
        )
        fund2 = Fund(
            name="Titanbay Venture Fund II",
            vintage_year=2024,
            target_size_usd=100_000_000,
            status="Fundraising",
        )
        db.add_all([fund1, fund2])
        db.flush()

        investor1 = Investor(
            name="Acme Pension Fund",
            investor_type="Institution",
            email="investments@acmepension.com",
        )
        investor2 = Investor(
            name="Jane Doe",
            investor_type="Individual",
            email="jane.doe@example.com",
        )
        investor3 = Investor(
            name="Doe Family Office",
            investor_type="Family Office",
            email="office@doefamily.com",
        )
        db.add_all([investor1, investor2, investor3])
        db.flush()

        db.add_all(
            [
                Investment(
                    fund_id=fund1.id,
                    investor_id=investor1.id,
                    amount_usd=10_000_000,
                    investment_date=date(2022, 9, 1),
                ),
                Investment(
                    fund_id=fund1.id,
                    investor_id=investor3.id,
                    amount_usd=5_000_000,
                    investment_date=date(2022, 11, 15),
                ),
                Investment(
                    fund_id=fund2.id,
                    investor_id=investor2.id,
                    amount_usd=500_000,
                    investment_date=date(2024, 3, 20),
                ),
            ]
        )

        db.commit()
        print("Seed data inserted successfully.")
    except Exception as e:
        db.rollback()
        print(f"Error seeding data: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
