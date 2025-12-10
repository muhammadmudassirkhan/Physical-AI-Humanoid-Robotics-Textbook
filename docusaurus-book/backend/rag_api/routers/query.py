from fastapi import APIRouter, HTTPException
from ..models.query import QueryRequest, QueryResponse, RAGResponse
from ..services.rag_service import rag_service
from ..services.vector_store_service import vector_store_service
from ..models.document import DocumentCreate
from typing import List

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """
    Query documents from the vector store
    """
    try:
        response = rag_service.query_documents(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error querying documents: {str(e)}")

@router.post("/rag", response_model=RAGResponse)
async def rag_query(request: QueryRequest):
    """
    Generate an answer using RAG (Retrieval Augmented Generation)
    """
    try:
        response = rag_service.generate_answer(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating RAG response: {str(e)}")

@router.post("/documents", response_model=dict)
async def add_document(doc_create: DocumentCreate):
    """
    Add a document to the vector store
    """
    try:
        doc = vector_store_service.add_document(doc_create)
        return {"message": "Document added successfully", "id": doc.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding document: {str(e)}")

@router.get("/documents", response_model=List[dict])
async def list_documents():
    """
    List all documents in the vector store
    """
    try:
        docs = vector_store_service.documents
        return [{"id": doc.id, "title": doc.title, "module": doc.module, "chapter": doc.chapter} for doc in docs]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing documents: {str(e)}")