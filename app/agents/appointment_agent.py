from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from app.core.config import settings
from app.database.postgres import SessionLocal
from app.database.models import Appointment

def run_appointment_agent(query: str, user_id: int):
    # Simplified logic: If it contains 'book' or 'schedule', we schedule a dummy appointment
    if "book" in query.lower() or "schedule" in query.lower():
        db = SessionLocal()
        new_apt = Appointment(patient_id=user_id, status="scheduled")
        db.add(new_apt)
        db.commit()
        db.close()
        return "I have successfully scheduled your appointment."
    
    llm = ChatGroq(groq_api_key=settings.GROQ_API_KEY, model_name="llama3-8b-8192")
    prompt = PromptTemplate.from_template("You manage appointments. Patient says: {query}")
    chain = prompt | llm
    return chain.invoke({"query": query}).content
