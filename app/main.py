from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine, Base

# import app.models.fund  # noqa: F401 — ensure models are registered before create_all
# import app.models.investor  # noqa: F401
# import app.models.investment  # noqa: F401
from app.routers import funds, investors, investments


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Titanbay Private Markets API",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(funds.router)
app.include_router(investors.router)
app.include_router(investments.router)
