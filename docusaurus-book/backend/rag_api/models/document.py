from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class Document(BaseModel):
    id: str
    title: str
    content: str
    source: str
    module: str
    chapter: str
    embedding: Optional[List[float]] = None
    metadata: Dict[str, Any] = {}
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class DocumentCreate(BaseModel):
    title: str
    content: str
    source: str
    module: str
    chapter: str
    metadata: Dict[str, Any] = {}

class DocumentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None