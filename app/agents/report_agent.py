from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from app.core.config import settings

def run_report_agent(query: str):
    llm = ChatGroq(groq_api_key=settings.GROQ_API_KEY, model_name="llama3-8b-8192")
    prompt = PromptTemplate.from_template("You are a medical report analyzer. Explain this simply: {query}")
    chain = prompt | llm
    return chain.invoke({"query": query}).content
