# 🚀 Smart Product Knowledge Hub

**AI-Powered Knowledge Retrieval for Product Managers**

An intelligent system combining **RAG (Retrieval-Augmented Generation)**, **MCP (Model Context Protocol)**, and advanced AI to instantly access product knowledge, customer insights, and strategic intelligence.

[![GitHub](https://img.shields.io/badge/GitHub-View%20Repo-blue)](https://github.com/karti479/smart-product-hub)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-18-blue)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-blue)](https://www.typescriptlang.org/)

## 🎯 Overview

**Problem**: Product Managers waste 3-5 hours weekly searching across Slack, Notion, Google Drive, emails, and scattered documents to find critical information.

**Solution**: One intelligent search bar powered by Claude AI that understands context and returns answers with complete source attribution. Search once, get everything.

## 🏗️ Architecture

```
┌─────────────────┐
│  React Frontend │  (Search UI, Results Display)
└────────┬────────┘
         │
┌─────────▼─────────────────┐
│  FastAPI Backend (RAG)    │  (Query Processing, LLM Integration)
├──────────────────────────┤
│ • LangChain RAG Pipeline  │
│ • Vector Embeddings      │
│ • Document Indexing      │
└────────┬────────┬────────┘
         │        │
    ┌────▼──┐  ┌──▼─────────────┐
    │Vector │  │ MCP Servers     │  (Data Integration)
    │  DB   │  ├─────────────────┤
    │Chroma │  │• Slack Server   │
    └───────┘  │• Notion Server  │
               │• File Server    │
               └─────────────────┘
```

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- Python 3.10+ ([download](https://www.python.org/))
- Node.js 18+ ([download](https://nodejs.org/))
- Anthropic API Key ([get free](https://console.anthropic.com))

### 1️⃣ Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

**Start Backend** (runs on `http://0.0.0.0:8000`):
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### 2️⃣ Frontend Setup (New Terminal)

```bash
cd frontend
npm install
npm start
```

✅ App opens at `http://localhost:3000`

### 3️⃣ Test It!
- Search: "What's our pricing strategy?"
- See AI-powered answer with sources
- Check sources panel for attribution

**For MCP Integration** (optional):
```bash
cd mcp-servers
python setup_mcp_servers.py
```

## 🧠 Key Features

### RAG (Retrieval-Augmented Generation)
- **Document Ingestion**: Automatically ingest PDFs, Markdown, and text files
- **Vector Embeddings**: Uses sentence-transformers for semantic search
- **Intelligent Retrieval**: Finds relevant documents based on query meaning
- **LLM Integration**: Claude AI provides context-aware answers

### MCP (Model Context Protocol)
- **Multi-source Integration**: Connect to Slack, Notion, Google Drive, local files
- **Real-time Data**: Fetch latest information from integrated sources
- **Extensible Architecture**: Easy to add new MCP servers

### Product Features
- 🔍 Natural language search across all product data
- 📊 Contextual answers with source attribution
- 🔄 Real-time document updates via MCP
- 📈 Search analytics and insights
- 💾 Knowledge base management

## 📁 Project Structure

```
smart-product-hub/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── rag_pipeline.py         # RAG implementation
│   ├── mcp_client.py           # MCP integration
│   ├── requirements.txt        # Python dependencies
│   └── data/                   # Sample documents
├── frontend/
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── pages/             # Pages
│   │   └── App.tsx            # Main app
│   ├── package.json           # Node dependencies
│   └── tsconfig.json          # TypeScript config
├── mcp-servers/
│   ├── slack_server.py        # Slack MCP integration
│   ├── notion_server.py       # Notion MCP integration
│   └── file_server.py         # File system MCP
├── docs/
│   ├── ARCHITECTURE.md        # Detailed architecture
│   ├── API.md                 # API documentation
│   └── MCP_SETUP.md          # MCP server setup guide
└── .github/
    └── workflows/
        └── tests.yml          # CI/CD pipeline
```

## 🔧 API Endpoints

### Search
```bash
POST /api/search
{
  "query": "What's our pricing strategy?",
  "top_k": 5,
  "use_mcp": true
}
```

### Ingest Documents
```bash
POST /api/ingest
{
  "file_url": "path/to/document.pdf"
}
```

### Get Knowledge Base Status
```bash
GET /api/status
```

## 🎓 Technical Highlights for Portfolio

### RAG Implementation
- End-to-end document ingestion pipeline
- Vector database for semantic search
- Prompt engineering for quality responses
- Citation and attribution tracking

### MCP Integration
- Multiple data source adapters
- Async data fetching
- Error handling and retry logic
- Type-safe MCP communication

### Production-Ready Code
- Type hints (TypeScript & Python)
- Error handling and logging
- API documentation
- Unit tests
- CI/CD pipeline

## 📚 Learning Resources

This project demonstrates:
- **RAG Pattern**: How to augment LLMs with external knowledge
- **MCP Protocol**: Building extensible AI applications
- **Full-Stack AI**: From backend to frontend
- **Product Thinking**: Solving real PM problems

## 🧪 Testing

```bash
cd backend
pytest tests/
```

## 📦 Deployment

See [DEPLOYMENT.md](docs/DEPLOYMENT.md) for production deployment on AWS/GCP.

## 🤝 Contributing

This is a portfolio project. Modifications welcome!

## 📄 License

MIT License

---

## 🎯 Why This Project Showcases Your PM Expertise

1. **Problem-Solution Fit**: Identified real PM pain point
2. **Technical Execution**: Built a working prototype with modern tech
3. **AI/ML Integration**: Demonstrates RAG and MCP knowledge
4. **Scalability**: Architecture supports growth
5. **Documentation**: Clear enough for developers to extend
6. **User-Centric Design**: Frontend focuses on PM workflows
7. **Production Mindset**: Error handling, logging, testing included

Perfect for demonstrating your ability to bridge product vision with technical implementation!
