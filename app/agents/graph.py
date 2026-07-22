from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from app.core.config import settings

from .support_agent import run_support_agent
from .report_agent import run_report_agent
from .knowledge_agent import run_knowledge_agent
from .appointment_agent import run_appointment_agent

class AgentState(TypedDict):
    query: str
    user_id: int
    intent: str
    response: str

def classify_intent(state: AgentState):
    llm = ChatGroq(groq_api_key=settings.GROQ_API_KEY, model_name="llama3-8b-8192")
    prompt = PromptTemplate.from_template(
        "Classify the following query into ONE of these categories: 'support', 'report', 'knowledge', 'appointment'.\n"
        "Query: {query}\n"
        "Category:"
    )
    chain = prompt | llm
    result = chain.invoke({"query": state["query"]}).content.strip().lower()
    
    intent = "support"
    for cat in ["support", "report", "knowledge", "appointment"]:
        if cat in result:
            intent = cat
            break
            
    return {"intent": intent}

def route_intent(state: AgentState):
    return state["intent"]

def handle_support(state: AgentState):
    return {"response": run_support_agent(state["query"])}

def handle_report(state: AgentState):
    return {"response": run_report_agent(state["query"])}

def handle_knowledge(state: AgentState):
    return {"response": run_knowledge_agent(state["query"])}

def handle_appointment(state: AgentState):
    return {"response": run_appointment_agent(state["query"], state["user_id"])}

# Build Graph
workflow = StateGraph(AgentState)

workflow.add_node("classifier", classify_intent)
workflow.add_node("support", handle_support)
workflow.add_node("report", handle_report)
workflow.add_node("knowledge", handle_knowledge)
workflow.add_node("appointment", handle_appointment)

workflow.set_entry_point("classifier")

workflow.add_conditional_edges(
    "classifier",
    route_intent,
    {
        "support": "support",
        "report": "report",
        "knowledge": "knowledge",
        "appointment": "appointment"
    }
)

workflow.add_edge("support", END)
workflow.add_edge("report", END)
workflow.add_edge("knowledge", END)
workflow.add_edge("appointment", END)

app_workflow = workflow.compile()

def run_agent(query: str, user_id: int) -> str:
    state = {"query": query, "user_id": user_id, "intent": "", "response": ""}
    result = app_workflow.invoke(state)
    return result["response"]
