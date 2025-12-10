from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import query
import uvicorn

app = FastAPI(
    title="Docusaurus Book RAG API",
    description="RAG (Retrieval Augmented Generation) API for the Docusaurus Book on Robotics",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(query.router, prefix="/api", tags=["query"])

@app.get("/")
def read_root():
    return {"message": "Docusaurus Book RAG API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)