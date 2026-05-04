# MCP (Model Context Protocol) Setup Guide

## What is MCP?

The Model Context Protocol (MCP) is a standardized interface for connecting AI models to external data sources. It enables applications like Smart Product Hub to integrate with multiple platforms (Slack, Notion, Google Drive, etc.) seamlessly.

## Architecture

```
Smart Product Hub
       │
       ├─ RAG Pipeline (Vector DB)
       │
       └─ MCP Client
           ├─ Slack MCP Server
           ├─ Notion MCP Server
           └─ FileSystem MCP Server
```

## MCP Servers Included

### 1. Slack MCP Server

**Purpose**: Fetch messages, threads, and discussions from Slack channels

**Features**:
- Search messages across multiple channels
- Retrieve thread conversations
- Access channel information
- Real-time message fetching

**Setup**:
```bash
# Get Slack Bot Token
# 1. Go to api.slack.com
# 2. Create new app
# 3. Generate Bot Token with scopes:
#    - channels:history
#    - channels:read
#    - chat:read

# Environment variable
export SLACK_BOT_TOKEN="xoxb-your-token-here"
```

**Usage**:
```python
from mcp_servers.servers import SlackMCPServer

slack = SlackMCPServer(slack_token="xoxb-...")
await slack.connect()

# Search messages
results = await slack.search_messages("roadmap", channels=["#product"])
```

---

### 2. Notion MCP Server

**Purpose**: Index and search Notion pages, databases, and documents

**Features**:
- Search pages and databases
- Retrieve page content
- Access database properties
- Query filtered results

**Setup**:
```bash
# Create Notion Integration
# 1. Go to notion.com/my-integrations
# 2. Create new integration
# 3. Set capabilities:
#    - Read content
#    - Query databases
# 4. Generate token

# Environment variable
export NOTION_TOKEN="secret_your-token-here"
```

**Usage**:
```python
from mcp_servers.servers import NotionMCPServer

notion = NotionMCPServer(notion_token="secret_...")
await notion.connect()

# Search pages
results = await notion.search_pages("strategy")
```

---

### 3. FileSystem MCP Server

**Purpose**: Index and search local files and documents

**Features**:
- Search by filename
- Filter by file type
- Read file contents
- Monitor directory changes

**Setup**:
```bash
# No setup required - uses local filesystem
# Default path: ./data
# Configure in config.py if needed

CHROMA_DB_PATH: str = "./data"
```

**Usage**:
```python
from mcp_servers.servers import FileSystemMCPServer

fs = FileSystemMCPServer(base_path="./documents")

# Search files
results = await fs.search_files("product", extensions=[".md", ".pdf"])
```

---

## Initializing MCP Servers

### In Backend
```python
from mcp_client import MCPClient

# Initialize MCP client
mcp_client = MCPClient()

# Connect to servers
await mcp_client.connect_server("slack", {
    "type": "slack",
    "token": os.getenv("SLACK_BOT_TOKEN")
})

await mcp_client.connect_server("notion", {
    "type": "notion",
    "token": os.getenv("NOTION_TOKEN")
})

# Fetch from all servers
results = await mcp_client.fetch_from_all_servers("query")
```

### Using CLI
```bash
cd mcp-servers
python setup_mcp_servers.py
```

---

## Configuration

### Environment Variables
```bash
# Slack
export SLACK_BOT_TOKEN="xoxb-your-bot-token"

# Notion
export NOTION_TOKEN="secret_your-notion-token"

# LLM
export ANTHROPIC_API_KEY="sk-ant-your-api-key"

# MCP
export MCP_TIMEOUT=30
export ENABLE_MCP=true
```

### Backend Config
```python
# backend/config.py

# MCP Configuration
ENABLE_MCP: bool = True           # Enable/disable MCP
MCP_TIMEOUT: int = 30             # Timeout in seconds
ALLOWED_ORIGINS: list = [         # CORS origins
    "http://localhost:3000",
    "http://localhost:8000"
]
```

---

## API Usage with MCP

### Search with MCP
```bash
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "what is our Q1 roadmap?",
    "top_k": 5,
    "use_mcp": true
  }'
```

### Connect New Server
```bash
curl -X POST http://localhost:8000/api/mcp/connect \
  -H "Content-Type: application/json" \
  -d '{
    "server_name": "slack",
    "server_type": "slack"
  }'
```

### List Connected Servers
```bash
curl http://localhost:8000/api/mcp/servers
```

---

## Creating Custom MCP Servers

### Template
```python
class CustomMCPServer:
    """Custom MCP Server Template"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.connected = False
        self.server_name = "custom-server"
    
    async def connect(self) -> bool:
        """Connect to external service"""
        try:
            # Your connection logic
            self.connected = True
            return True
        except Exception as e:
            return False
    
    async def fetch_data(self, query: str) -> List[Dict[str, Any]]:
        """Fetch data from external service"""
        if not self.connected:
            return []
        
        # Your fetch logic
        return [{"data": "..."}]
    
    def get_server_info(self) -> Dict[str, Any]:
        """Return server metadata"""
        return {
            "name": self.server_name,
            "connected": self.connected,
            "capabilities": ["fetch_data"]
        }
```

### Register Custom Server
```python
# In backend/main.py

from custom_server import CustomMCPServer

# During startup
custom_server = CustomMCPServer(config={...})
await custom_server.connect()
mcp_client.connected_servers["custom"] = custom_server
```

---

## Troubleshooting

### Server Won't Connect
1. Check token/credentials in environment
2. Verify API permissions
3. Check network connectivity
4. Enable debug logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Slow Searches with MCP
1. MCP calls are async - normal if multiple servers
2. Reduce `top_k` parameter
3. Filter by specific servers
4. Check server API rate limits

### Data Not Appearing
1. Verify MCP server is connected: `GET /api/mcp/servers`
2. Check data is available in source (Slack, Notion)
3. Verify permissions for integration
4. Check logs for errors

---

## Performance Tips

1. **Cache Results**: Store common queries
2. **Pagination**: Use limits for large result sets
3. **Async Operations**: Always use async/await
4. **Batch Requests**: Combine multiple queries
5. **Index Data**: Pre-index popular documents

---

## Security Best Practices

1. **Token Storage**: Keep tokens in environment variables
2. **Permissions**: Use minimal required scopes
3. **Data Retention**: Don't cache sensitive data
4. **Encryption**: Use HTTPS in production
5. **Access Control**: Implement authentication

---

## Advanced: MCP Protocol Spec

MCP defines standard interfaces:

```json
{
  "method": "fetch_data",
  "params": {
    "query": "search term",
    "filters": {
      "type": "document",
      "date_range": "7d"
    },
    "limit": 10
  }
}
```

Response:
```json
{
  "status": "success",
  "data": [
    {
      "id": "unique-id",
      "source": "slack",
      "content": "...",
      "metadata": {}
    }
  ]
}
```

---

## Resources

- [MCP Protocol Documentation](https://modelcontextprotocol.io)
- [Slack API Docs](https://api.slack.com)
- [Notion API Docs](https://developers.notion.com)
- [Smart Product Hub Docs](./ARCHITECTURE.md)
