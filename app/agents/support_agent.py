from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from app.core.config import settings

def run_support_agent(query: str):
    llm = ChatGroq(groq_api_key=settings.GROQ_API_KEY, model_name="llama3-8b-8192")
    prompt = PromptTemplate.from_template("You are a helpful healthcare assistant. Patient says: {query}")
    chain = prompt | llm
    return chain.invoke({"query": query}).content
