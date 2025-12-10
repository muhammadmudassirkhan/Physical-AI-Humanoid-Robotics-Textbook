from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class QueryRequest(BaseModel):
    query: str
    module_filter: Optional[str] = None  # Filter by specific module (e.g., "module-1-ros2-basics")
    chapter_filter: Optional[str] = None  # Filter by specific chapter
    max_results: Optional[int] = 5        # Maximum number of results to return
    include_metadata: Optional[bool] = True  # Whether to include document metadata

class QueryResponse(BaseModel):
    query: str
    results: List[Dict[str, Any]]
    context: str  # Combined context from retrieved documents
    sources: List[str]  # List of source documents used
    timestamp: str

class RAGResponse(BaseModel):
    query: str
    answer: str
    sources: List[Dict[str, Any]]
    confidence: float  # Confidence score between 0 and 1
    timestamp: str