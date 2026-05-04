# Quick Start Guide - Smart Product Knowledge Hub

## 🚀 Get Running in 10 Minutes

### Prerequisites Check
- [ ] Python 3.10+ (`python --version`)
- [ ] Node.js 18+ (`node --version`)
- [ ] Anthropic API Key (get from [console.anthropic.com](https://console.anthropic.com))

---

## 🔧 Setup Steps

### 1️⃣ Backend Setup (5 min)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env - add your API key
# ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Start Backend:**
```bash
python -m uvicorn main:app --reload
```

✅ Backend running at `http://localhost:8000`

**Test it:**
```bash
curl http://localhost:8000/health
# Should return: {"status": "healthy", ...}
```

---

### 2️⃣ Frontend Setup (3 min)

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm start
```

✅ Frontend running at `http://localhost:3000`

---

### 3️⃣ Try It Out!

1. **Open** `http://localhost:3000`
2. **Type a question** in the search box:
   - "What's our pricing strategy?"
   - "Tell me about our market opportunity"
   - "What user research did we do?"
3. **Hit Enter** - get AI-powered answer with sources!

---

## 📚 Sample Documents

The backend includes sample docs for testing:
- `backend/data/SAMPLE_STRATEGY.md` - Product strategy
- `backend/data/USER_RESEARCH.md` - User research findings

Add your own docs:
```bash
# PUT DOCS IN: backend/data/

# Then upload via API:
curl -X POST http://localhost:8000/api/ingest-from-path \
  -H "Content-Type: application/json" \
  -d '{"file_path": "backend/data/my_document.md"}'
```

---

## 🔌 Enable MCP Servers (Optional)

```bash
cd mcp-servers
python setup_mcp_servers.py
```

Then in search, check "Include MCP data sources" to fetch from:
- Slack (with token)
- Notion (with token)
- File system (no setup needed)

---

## 📖 What to Read Next

For **Technical Understanding**:
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - System design
- [docs/API.md](docs/API.md) - All endpoints
- [docs/MCP_SETUP.md](docs/MCP_SETUP.md) - Integration guide

For **Product Understanding** (Great for interviews!):
- [docs/PRODUCT_REQUIREMENTS.md](docs/PRODUCT_REQUIREMENTS.md) - PM thinking
- [README.md](README.md) - Project overview

For **Deployment**:
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) - Production setup

---

## 🧪 API Examples

### Search with AI Answer
```bash
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is our pricing strategy?",
    "top_k": 5,
    "use_mcp": false
  }'
```

### Get Knowledge Base Status
```bash
curl http://localhost:8000/api/status
```

### View Interactive Docs
Open: `http://localhost:8000/docs`

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.10+

# Check dependencies
pip list | grep langchain

# Clear cache and reinstall
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend won't start
```bash
# Check Node version
node --version  # Should be 18+

# Clear npm cache
npm cache clean --force
npm install
npm start
```

### API key error
```bash
# Check .env has API key
cat backend/.env | grep ANTHROPIC

# Get new key from https://console.anthropic.com
# Make sure it starts with: sk-ant-
```

### Port already in use
```bash
# Backend (8000)
lsof -i :8000
kill -9 <PID>

# Frontend (3000)
lsof -i :3000
kill -9 <PID>
```

---

## 📊 Project Stats

| Component | Tech | Purpose |
|-----------|------|---------|
| **Frontend** | React + TypeScript | Search UI & results display |
| **Backend** | FastAPI + Python | RAG pipeline & API |
| **RAG** | LangChain + Claude | Intelligent search & answers |
| **Vector DB** | Chroma | Document embeddings storage |
| **MCP** | Custom servers | Multi-source integration |

---

## 💡 Next Steps

### To Showcase in Portfolio:
1. ✅ Get running locally (you're here!)
2. **Add more sample docs** for better demos
3. **Record a short demo video** (2-3 min)
4. **Push to GitHub** - follow [GITHUB_SETUP.md](GITHUB_SETUP.md)
5. **Link from portfolio** - add to projects section
6. **In interviews**, discuss:
   - How RAG augments LLM (more accurate, sourced answers)
   - How MCP enables integrations (single API, multiple sources)
   - PM thinking in [docs/PRODUCT_REQUIREMENTS.md](docs/PRODUCT_REQUIREMENTS.md)
   - Scalability considerations

### To Improve:
- [ ] Add user authentication (Firebase)
- [ ] Build analytics dashboard
- [ ] Add decision tracking feature
- [ ] Create Slack bot integration
- [ ] Deploy to production (AWS/Heroku)
- [ ] Get real user feedback

---

## 🎯 Interview Talking Points

**"This project demonstrates..."**

1. **Technical Execution**
   - "I built end-to-end RAG system with LangChain + Claude"
   - "Implemented MCP to integrate multiple data sources"
   - "Full-stack: React frontend + FastAPI backend"

2. **Product Thinking** (Read PRODUCT_REQUIREMENTS.md!)
   - "Solved real problem: PMs losing time finding info"
   - "Market opportunity: $50B product software market"
   - "Built freemium model: free tier → $99/mo professional"

3. **AI/ML Knowledge**
   - "RAG pattern: retrieval + generation for accurate answers"
   - "Semantic search: vector embeddings for meaning-based matching"
   - "Prompt engineering: structured prompts for consistent output"

4. **Problem Solving**
   - "How would you handle hallucinations?" 
     → Source attribution, confidence scores
   - "Scale to 10k teams?"
     → Horizontal scaling, Redis cache, distributed embeddings

---

## 📞 Questions?

Check the docs folder or open a GitHub issue. Good luck! 🚀

