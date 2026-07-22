from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from app.core.config import settings
from app.rag.document_processor import query_documents

def run_knowledge_agent(query: str):
    docs = query_documents("hospital_knowledge", query)
    context = ""
    if docs and 'documents' in docs and docs['documents']:
        context = " ".join(docs['documents'][0])
    
    llm = ChatGroq(groq_api_key=settings.GROQ_API_KEY, model_name="llama3-8b-8192")
    prompt = PromptTemplate.from_template("Use this context to answer the hospital question: {context}\n\nQuestion: {query}")
    chain = prompt | llm
    return chain.invoke({"context": context, "query": query}).content
