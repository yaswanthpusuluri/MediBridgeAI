from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from app.database.postgres import get_db
from app.database.models import User, Appointment
from app.api.auth import get_current_user
# We will import agent logic here later
from app.agents.graph import run_agent

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(request: ChatRequest, current_user: User = Depends(get_current_user)):
    # Run the langgraph multi-agent workflow
    result = run_agent(request.message, current_user.id)
    return ChatResponse(response=result)

@router.get("/appointments")
def get_appointments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role == "doctor":
        apps = db.query(Appointment).filter(Appointment.doctor_id == current_user.id).all()
    else:
        apps = db.query(Appointment).filter(Appointment.patient_id == current_user.id).all()
    return apps
