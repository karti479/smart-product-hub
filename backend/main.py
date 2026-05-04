"""
FastAPI Main Application
REST API for the Smart Product Knowledge Hub
"""

import logging
from typing import Optional
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import tempfile
import os

from config import settings
from rag_pipeline import RAGPipeline
from mcp_client import MCPClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description="AI-powered knowledge retrieval system for Product Managers"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG and MCP
rag_pipeline = RAGPipeline()
mcp_client = MCPClient()


# ============= Pydantic Models =============

class SearchQuery(BaseModel):
    query: str
    top_k: Optional[int] = 5
    use_mcp: Optional[bool] = False


class SearchResponse(BaseModel):
    answer: str
    sources: list
    context_used: int
    status: str


class IngestionResponse(BaseModel):
    status: str
    file: Optional[str] = None
    chunks_created: Optional[int] = None
    error: Optional[str] = None


class StatusResponse(BaseModel):
    status: str
    document_chunks: int
    embedding_model: str
    mcp_servers: list


# ============= Health Check =============

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "api": settings.API_TITLE,
        "version": settings.API_VERSION
    }


# ============= Search Endpoints =============

@app.post("/api/search", response_model=SearchResponse)
async def search(query: SearchQuery):
    """
    Search the knowledge base and get AI-generated answers
    
    Args:
        query: SearchQuery object with query and options
        
    Returns:
        SearchResponse with answer and sources
    """
    try:
        logger.info(f"Search query: {query.query}")
        
        # Retrieve context from vector DB
        context_docs = rag_pipeline.retrieve_context(query.query, query.top_k)
        
        # If MCP enabled, fetch additional context
        if query.use_mcp and settings.ENABLE_MCP:
            logger.info("Fetching additional context from MCP servers")
            # Additional MCP context would be integrated here
        
        # Generate answer
        result = rag_pipeline.generate_answer(query.query, context_docs)
        
        return SearchResponse(**result)
        
    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/search/documents")
async def search_documents(query: str, top_k: int = 5):
    """
    Search for relevant documents without generating an answer
    
    Args:
        query: Search query
        top_k: Number of results to return
        
    Returns:
        List of relevant documents
    """
    try:
        documents = rag_pipeline.retrieve_context(query, top_k)
        return {
            "query": query,
            "results_count": len(documents),
            "documents": documents
        }
    except Exception as e:
        logger.error(f"Document search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= Document Ingestion =============

@app.post("/api/ingest", response_model=IngestionResponse)
async def ingest_document(file: UploadFile = File(...)):
    """
    Ingest a document into the knowledge base
    
    Args:
        file: Document file to ingest
        
    Returns:
        IngestionResponse with result
    """
    try:
        # Save uploaded file to temp location
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Ingest document
            result = rag_pipeline.ingest_document(
                tmp_path,
                metadata={"source": file.filename}
            )
            
            logger.info(f"Document ingested: {file.filename}")
            return IngestionResponse(**result)
            
        finally:
            # Clean up temp file
            os.unlink(tmp_path)
            
    except Exception as e:
        logger.error(f"Ingestion error: {str(e)}")
        return IngestionResponse(status="error", error=str(e))


@app.post("/api/ingest-from-path")
async def ingest_from_path(file_path: str):
    """
    Ingest a document from a local file path
    
    Args:
        file_path: Path to the file
        
    Returns:
        IngestionResponse with result
    """
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        result = rag_pipeline.ingest_document(file_path)
        return IngestionResponse(**result)
        
    except Exception as e:
        logger.error(f"Ingestion error: {str(e)}")
        return IngestionResponse(status="error", error=str(e))


# ============= Status Endpoints =============

@app.get("/api/status", response_model=StatusResponse)
async def get_status():
    """Get knowledge base status and statistics"""
    try:
        stats = rag_pipeline.get_knowledge_base_stats()
        mcp_servers = mcp_client.get_connected_servers()
        
        return StatusResponse(
            status="success",
            document_chunks=stats.get("document_chunks", 0),
            embedding_model=stats.get("embedding_model", "unknown"),
            mcp_servers=mcp_servers
        )
    except Exception as e:
        logger.error(f"Status error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/mcp/servers")
async def get_mcp_servers():
    """Get list of connected MCP servers"""
    return {
        "connected_servers": mcp_client.get_connected_servers(),
        "total": len(mcp_client.get_connected_servers())
    }


# ============= MCP Endpoints =============

@app.post("/api/mcp/connect")
async def connect_mcp_server(server_name: str, server_type: str):
    """
    Connect to an MCP server
    
    Args:
        server_name: Name of the server
        server_type: Type of server (slack, notion, files, etc.)
        
    Returns:
        Connection result
    """
    try:
        config = {"type": server_type}
        success = await mcp_client.connect_server(server_name, config)
        
        return {
            "status": "success" if success else "failed",
            "server": server_name,
            "type": server_type
        }
    except Exception as e:
        logger.error(f"MCP connection error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= Root Endpoint =============

@app.get("/")
async def root():
    """API root with documentation"""
    return {
        "api": settings.API_TITLE,
        "version": settings.API_VERSION,
        "endpoints": {
            "health": "/health",
            "search": "/api/search",
            "ingest": "/api/ingest",
            "status": "/api/status",
            "docs": "/docs"
        },
        "documentation": "Visit /docs for full API documentation"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
