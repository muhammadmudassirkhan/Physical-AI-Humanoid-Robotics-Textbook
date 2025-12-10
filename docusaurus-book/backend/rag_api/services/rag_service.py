from typing import List, Dict, Any
from .vector_store_service import vector_store_service
from ..models.query import QueryRequest, QueryResponse, RAGResponse
import openai
from datetime import datetime
import os

class RAGService:
    def __init__(self):
        """
        Initialize RAG service
        """
        # Get OpenAI API key from environment variable
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        openai.api_key = api_key

    def query_documents(self, request: QueryRequest) -> QueryResponse:
        """
        Query documents from the vector store
        """
        # Search for similar documents
        search_results = vector_store_service.search(
            query=request.query,
            top_k=request.max_results,
            module_filter=request.module_filter,
            chapter_filter=request.chapter_filter
        )

        # Combine content from results as context
        context_parts = [result["content"] for result in search_results]
        context = "\n\n".join(context_parts)

        # Extract sources
        sources = [result["source"] for result in search_results]

        response = QueryResponse(
            query=request.query,
            results=search_results,
            context=context,
            sources=sources,
            timestamp=datetime.now().isoformat()
        )

        return response

    def generate_answer(self, request: QueryRequest) -> RAGResponse:
        """
        Generate an answer using RAG (Retrieval Augmented Generation)
        """
        # First, retrieve relevant documents
        query_response = self.query_documents(request)

        # Prepare the prompt for the LLM
        prompt = f"""
        You are an expert assistant for a robotics education book. Use the following context to answer the question.
        If the context doesn't contain enough information, say so.

        Context:
        {query_response.context}

        Question: {request.query}

        Answer:
        """

        # Call OpenAI API to generate the answer
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # You can change this to gpt-4 if preferred
            messages=[
                {"role": "system", "content": "You are a helpful assistant for a robotics education book. Answer questions based on the provided context."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.3
        )

        answer = response.choices[0].message.content.strip()

        # Prepare sources for the response
        sources = []
        for result in query_response.results:
            sources.append({
                "id": result["id"],
                "title": result["title"],
                "source": result["source"],
                "module": result["module"],
                "chapter": result["chapter"],
                "similarity": result["similarity"]
            })

        rag_response = RAGResponse(
            query=request.query,
            answer=answer,
            sources=sources,
            confidence=0.8,  # Placeholder confidence, could be calculated based on similarity scores
            timestamp=datetime.now().isoformat()
        )

        return rag_response

# Global instance
rag_service = RAGService()