from typing import List, Dict, Any, Optional
from .embedding_service import embedding_service
from ..models.document import Document, DocumentCreate
import numpy as np
import json
import os
from datetime import datetime

class VectorStoreService:
    def __init__(self, storage_path: str = "vector_store.json"):
        """
        Initialize vector store service
        """
        self.storage_path = storage_path
        self.documents: List[Document] = []
        self.embeddings: List[List[float]] = []
        self.load_from_file()

    def add_document(self, doc_create: DocumentCreate) -> Document:
        """
        Add a document to the vector store with its embedding
        """
        # Generate embedding for the document content
        embedding = embedding_service.generate_embedding(doc_create.content)

        # Create document with generated ID and embedding
        doc = Document(
            id=f"doc_{len(self.documents) + 1:05d}",
            title=doc_create.title,
            content=doc_create.content,
            source=doc_create.source,
            module=doc_create.module,
            chapter=doc_create.chapter,
            embedding=embedding,
            metadata=doc_create.metadata
        )

        # Add to collections
        self.documents.append(doc)
        self.embeddings.append(embedding)

        # Persist to file
        self.save_to_file()

        return doc

    def search(self, query: str, top_k: int = 5, module_filter: Optional[str] = None,
               chapter_filter: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for documents similar to the query
        """
        # Generate embedding for the query
        query_embedding = embedding_service.generate_embedding(query)

        # Filter documents based on module/chapter if specified
        filtered_indices = []
        for i, doc in enumerate(self.documents):
            if module_filter and doc.module != module_filter:
                continue
            if chapter_filter and doc.chapter != chapter_filter:
                continue
            filtered_indices.append(i)

        if not filtered_indices:
            return []

        # Get embeddings for filtered documents
        filtered_embeddings = [self.embeddings[i] for i in filtered_indices]

        # Find most similar documents
        similar_indices_with_scores = embedding_service.find_most_similar(
            query_embedding, filtered_embeddings, top_k
        )

        # Map back to original document indices and return results
        results = []
        for filtered_idx, similarity in similar_indices_with_scores:
            original_idx = filtered_indices[filtered_idx]
            doc = self.documents[original_idx]
            results.append({
                "id": doc.id,
                "title": doc.title,
                "content": doc.content,
                "source": doc.source,
                "module": doc.module,
                "chapter": doc.chapter,
                "similarity": similarity,
                "metadata": doc.metadata
            })

        return results

    def get_document_by_id(self, doc_id: str) -> Optional[Document]:
        """
        Retrieve a document by its ID
        """
        for doc in self.documents:
            if doc.id == doc_id:
                return doc
        return None

    def save_to_file(self):
        """
        Save vector store to file
        """
        data = {
            "documents": [doc.dict() for doc in self.documents],
            "embeddings": self.embeddings,
            "timestamp": datetime.now().isoformat()
        }

        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self):
        """
        Load vector store from file
        """
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # Reconstruct documents
                self.documents = [Document(**doc_data) for doc_data in data.get("documents", [])]
                self.embeddings = data.get("embeddings", [])
            except Exception as e:
                print(f"Error loading vector store from file: {e}")
                self.documents = []
                self.embeddings = []

# Global instance
vector_store_service = VectorStoreService()