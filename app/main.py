from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.api.endpoints import router as api_router
from app.database.postgres import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MediBridge AI", description="Enterprise Healthcare Intelligence Platform")

app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(api_router, prefix="/api/v1", tags=["api"])

@app.get("/")
def read_root():
    return {"message": "Welcome to MediBridge AI"}
