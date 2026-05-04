# Architecture Documentation

## System Overview

Smart Product Knowledge Hub is a full-stack AI application that combines RAG, MCP, and LLM technologies to create an intelligent knowledge retrieval system for Product Managers.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React/TS)                       │
│  • Search UI                                                     │
│  • Results Display with Source Attribution                      │
│  • MCP Server Status Dashboard                                  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST
┌────────────────────────▼────────────────────────────────────────┐
│                    FastAPI Backend                               │
├────────────────────────────────────────────────────────────────┤
│  • Query Handler                                                │
│  • RAG Pipeline Orchestration                                   │
│  • MCP Client                                                   │
└────┬───────────────────────┬────────────────────────┬──────────┘
     │                       │                        │
┌────▼────────┐   ┌──────────▼──────┐   ┌────────────▼──────────┐
│  Vector DB   │   │  LLM (Claude)   │   │  MCP Server Manager   │
│  (Chroma)    │   │                 │   │                       │
└──────────────┘   └─────────────────┘   └──────┬───────┬────┬───┘
                                                  │       │    │
                                        ┌─────────▼─┐ ┌──▼──┐ │
                                        │ Slack API │ │Notion│ │
                                        └───────────┘ └──────┘ │
                                                        ┌──────▼──┐
                                                        │FileSystem│
                                                        └──────────┘
```

## Component Details

### Frontend (React + TypeScript)
- **Location**: `frontend/`
- **Tech Stack**: React 18, TypeScript, Tailwind CSS, Zustand
- **Key Components**:
  - `SearchBox`: Main search interface
  - `ResultsDisplay`: Renders AI-generated answers with sources
  - `Features`: Showcases capabilities

**Key Responsibilities**:
- User input handling
- API communication
- Results visualization
- State management (Zustand store)

### Backend (FastAPI + Python)
- **Location**: `backend/`
- **Key Modules**:
  
#### `main.py` - FastAPI Application
- REST API endpoints for search, ingestion, and status
- CORS configuration
- Request/response handling
- Error management

#### `rag_pipeline.py` - RAG Implementation
- Document ingestion (PDF, Markdown, Text)
- Text chunking and splitting
- Vector embeddings (HuggingFace)
- Semantic similarity search
- LLM-based answer generation

**Key Methods**:
- `ingest_document()`: Add documents to knowledge base
- `retrieve_context()`: Find relevant documents via semantic search
- `generate_answer()`: Use Claude to answer with context
- `search()`: End-to-end pipeline

#### `mcp_client.py` - MCP Integration
- MCP server connections
- Multi-source data fetching
- Async operations
- Server management

**MCP Servers**:
- **Slack**: Fetch messages, threads from channels
- **Notion**: Search pages and databases
- **FileSystem**: Index and search local documents

#### `config.py` - Configuration
- Environment variables management
- Model settings
- Vector database configuration
- CORS settings

### Vector Database (Chroma)
- **Storage**: `chroma_db/` directory
- **Purpose**: Store document embeddings for semantic search
- **Embedding Model**: sentence-transformers/all-MiniLM-L6-v2
- **Persistence**: Automatic disk persistence

### LLM Integration (Claude)
- **Model**: Claude 3.5 Sonnet
- **Provider**: Anthropic API
- **Temperature**: 0.7 (balanced creativity/accuracy)
- **Max Tokens**: 1024

## Data Flow

### Search Flow
1. User enters query in React frontend
2. Frontend sends POST request to `/api/search`
3. Backend retrieves relevant documents from vector DB via semantic search
4. Optional: Fetch additional context from MCP servers
5. Claude LLM generates answer using retrieved context
6. Backend returns answer with source attribution
7. Frontend displays results with relevance scores

### Ingestion Flow
1. User uploads document via frontend or provides file path
2. Backend receives document in `/api/ingest` or `/api/ingest-from-path`
3. Document is parsed based on file type
4. Text is chunked into manageable pieces
5. Chunks are embedded using sentence-transformers
6. Embeddings are stored in Chroma vector DB
7. Metadata is preserved for source attribution

### MCP Integration Flow
1. Backend initializes MCP client connections
2. When search includes MCP flag, fetch from available servers
3. Combine MCP results with vector DB results
4. Augment context with latest data from integrated sources
5. Generate comprehensive answer using full context

## API Endpoints

### Search
- **POST** `/api/search` - Search with AI answer generation
- **GET** `/api/search/documents` - Search documents without LLM

### Ingestion
- **POST** `/api/ingest` - Upload and ingest document
- **POST** `/api/ingest-from-path` - Ingest from file path

### Status
- **GET** `/api/status` - Knowledge base statistics
- **GET** `/api/mcp/servers` - Connected MCP servers
- **POST** `/api/mcp/connect` - Connect new MCP server

### System
- **GET** `/health` - Health check
- **GET** `/` - API documentation

## Technology Decisions

### Why FastAPI?
- Async support for concurrent operations
- Built-in Swagger documentation
- Type hints and validation with Pydantic
- High performance
- Easy CORS handling

### Why LangChain?
- Abstraction over LLM providers
- Built-in RAG patterns
- Document loading utilities
- LLM chaining capabilities
- Rich ecosystem

### Why Chroma?
- Lightweight vector database
- Built-in embedding support
- Persistent storage
- Zero-configuration
- Python-native

### Why React + TypeScript?
- Type safety reduces bugs
- Component reusability
- Fast development
- Rich ecosystem
- Strong tooling

## Scalability Considerations

### For Production:
1. **Vector DB**: Scale from Chroma to Pinecone or Weaviate
2. **LLM**: Use Anthropic's API with rate limiting
3. **Backend**: Deploy on AWS Lambda or Kubernetes
4. **Frontend**: Use CDN for static assets
5. **Caching**: Add Redis for frequent queries
6. **Database**: Add PostgreSQL for audit logs

### Performance Optimization:
- Batch embeddings for faster ingestion
- Cache search results
- Implement pagination
- Use query rewriting for complex searches
- Add monitoring and metrics

## Security Considerations

1. **API Keys**: Store in environment variables
2. **CORS**: Restrict to allowed origins
3. **Input Validation**: Pydantic models for all inputs
4. **Rate Limiting**: Implement to prevent abuse
5. **Document Access**: Consider adding authorization
6. **Data Privacy**: GDPR compliance for stored data
