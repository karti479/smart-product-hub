# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication required. Add JWT tokens for production.

## Response Format
All responses are JSON with the following structure:
```json
{
  "status": "success|error",
  "data": {}
}
```

---

## Endpoints

### 🔍 Search Endpoints

#### Search with AI Answer
```http
POST /api/search
Content-Type: application/json

{
  "query": "What's our pricing strategy?",
  "top_k": 5,
  "use_mcp": false
}
```

**Response:**
```json
{
  "answer": "Based on our product strategy...",
  "sources": [
    {
      "file": "SAMPLE_STRATEGY.md",
      "relevance": 0.95
    }
  ],
  "context_used": 3,
  "status": "success"
}
```

**Parameters:**
- `query` (string, required): Your question
- `top_k` (integer, optional): Number of documents to retrieve (default: 5)
- `use_mcp` (boolean, optional): Include MCP data sources (default: false)

**Status Codes:**
- `200 OK` - Successful search
- `500 Internal Server Error` - Search failed

---

#### Search Documents
```http
GET /api/search/documents?query=pricing&top_k=5
```

**Response:**
```json
{
  "query": "pricing",
  "results_count": 2,
  "documents": [
    {
      "content": "Our pricing strategy includes...",
      "metadata": {
        "source": "SAMPLE_STRATEGY.md"
      },
      "relevance_score": 0.92
    }
  ]
}
```

**Parameters:**
- `query` (string, required): Search term
- `top_k` (integer, optional): Number of results (default: 5)

---

### 📄 Document Ingestion

#### Upload and Ingest Document
```http
POST /api/ingest
Content-Type: multipart/form-data

file=@document.pdf
```

**Response:**
```json
{
  "status": "success",
  "file": "document.pdf",
  "chunks_created": 45,
  "total_tokens": 8234
}
```

**Supported Formats:**
- `.pdf` - PDF files
- `.md` - Markdown files
- `.txt` - Text files

**Status Codes:**
- `200 OK` - Document ingested successfully
- `400 Bad Request` - Unsupported file type

---

#### Ingest from File Path
```http
POST /api/ingest-from-path?file_path=/path/to/document.md
```

**Response:**
```json
{
  "status": "success",
  "file": "document.md",
  "chunks_created": 32,
  "total_tokens": 5123
}
```

**Parameters:**
- `file_path` (string, required): Absolute path to file

---

### 📊 Status Endpoints

#### Get Knowledge Base Status
```http
GET /api/status
```

**Response:**
```json
{
  "status": "success",
  "document_chunks": 147,
  "embedding_model": "all-MiniLM-L6-v2",
  "mcp_servers": ["slack", "notion", "filesystem"]
}
```

---

#### Get Connected MCP Servers
```http
GET /api/mcp/servers
```

**Response:**
```json
{
  "connected_servers": ["slack", "notion", "filesystem"],
  "total": 3
}
```

---

### 🔗 MCP Integration

#### Connect MCP Server
```http
POST /api/mcp/connect?server_name=slack&server_type=slack
```

**Response:**
```json
{
  "status": "success",
  "server": "slack",
  "type": "slack"
}
```

**Parameters:**
- `server_name` (string, required): Friendly name for server
- `server_type` (string, required): Type of server (slack, notion, files)

**Available Types:**
- `slack` - Slack workspace
- `notion` - Notion workspace
- `files` - File system directory

---

### 🏥 System Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "api": "Smart Product Knowledge Hub API",
  "version": "1.0.0"
}
```

---

#### API Root
```http
GET /
```

**Response:**
```json
{
  "api": "Smart Product Knowledge Hub API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/health",
    "search": "/api/search",
    "ingest": "/api/ingest",
    "status": "/api/status",
    "docs": "/docs"
  },
  "documentation": "Visit /docs for full API documentation"
}
```

---

## Error Handling

All errors return appropriate HTTP status codes with error messages:

```json
{
  "status": "error",
  "error": "File not found: /path/to/file.pdf"
}
```

**Common Errors:**
- `400 Bad Request` - Invalid parameters
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## Usage Examples

### Python
```python
import requests

# Search
response = requests.post(
    'http://localhost:8000/api/search',
    json={
        'query': 'pricing strategy',
        'top_k': 5,
        'use_mcp': True
    }
)
result = response.json()
print(result['answer'])

# Ingest
with open('product.pdf', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/api/ingest', files=files)
    print(response.json())
```

### JavaScript
```javascript
// Search
const response = await fetch('http://localhost:8000/api/search', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    query: 'pricing strategy',
    top_k: 5,
    use_mcp: true
  })
});

const result = await response.json();
console.log(result.answer);
```

### cURL
```bash
# Search
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "pricing strategy",
    "top_k": 5,
    "use_mcp": false
  }'

# Get Status
curl http://localhost:8000/api/status

# Check Health
curl http://localhost:8000/health
```

---

## Rate Limiting
Not implemented in v1.0. Add for production deployment.

## Pagination
Not implemented. Use `top_k` parameter to limit results.

## Caching
Responses are not cached. Add Redis for performance.

---

## Swagger Documentation
Access interactive API documentation at:
```
http://localhost:8000/docs
```

See full OpenAPI spec at:
```
http://localhost:8000/openapi.json
```
