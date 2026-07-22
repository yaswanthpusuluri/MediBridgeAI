from app.rag.document_processor import add_document, query_documents

def test_rag_functions_exist():
    assert callable(add_document)
    assert callable(query_documents)
