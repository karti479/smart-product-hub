# 🎯 GETTING STARTED - Smart Product Knowledge Hub

Your portfolio project is **ready**! Follow this guide to get running.

---

## 🚀 5-Minute Quick Start

### Step 1: Backend Setup (2 min)

```powershell
cd c:\Users\amita\Downloads\smart-product-hub\backend

# Create environment
python -m venv venv
venv\Scripts\activate

# Install
pip install -r requirements.txt

# Setup config
cp .env.example .env
# Edit .env - add your API key from https://console.anthropic.com
# Change this line: ANTHROPIC_API_KEY=sk-ant-your-key-here
```

✅ Edit `.env` file now and add your API key!

### Step 2: Start Backend (New PowerShell)

```powershell
cd c:\Users\amita\Downloads\smart-product-hub\backend
venv\Scripts\activate
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

✅ Should show: `Uvicorn running on http://0.0.0.0:8000`

### Step 3: Frontend Setup (New PowerShell)

```powershell
cd c:\Users\amita\Downloads\smart-product-hub\frontend
npm install
npm start
```

✅ Browser should open at `http://localhost:3000`

### Step 4: Test!

1. Open http://localhost:3000
2. Search: "What's our pricing strategy?"
3. See AI answer with sources
4. ✅ Success!

---

## 📊 Your App Structure

```
smart-product-hub/
├── backend/         ← FastAPI (Port 8000)
├── frontend/        ← React App (Port 3000)
├── mcp-servers/     ← Data integrations
└── docs/           ← Documentation
```

---

## 🔑 Important Files

| File | Purpose | Action |
|------|---------|--------|
| `backend/.env.example` | Config template | Copy to .env, add API key |
| `GITHUB_PUSH.md` | GitHub instructions | Follow to push repo |
| `PUBLIC_ACCESS.md` | Share with others | After running locally |
| `docs/PRODUCT_REQUIREMENTS.md` | PM thinking | Read before interviews |

---

## 🌐 Make It Accessible

**For local network access:**

1. Find your IP: `ipconfig` (look for IPv4)
2. Example: `192.168.1.100`
3. Edit `frontend/.env.development`:
   ```
   REACT_APP_API_URL=http://192.168.1.100:8000
   ```
4. Share: `http://192.168.1.100:3000`
5. Others can access from their machines!

**For internet access:**
- See `PUBLIC_ACCESS.md` for ngrok setup
- Or deploy to AWS/Heroku

---

## 📤 Push to GitHub

Follow `GITHUB_PUSH.md`:

```powershell
cd c:\Users\amita\Downloads\smart-product-hub

git config --global user.name "karti479"
git config --global user.email "your@email.com"

git init
git add .
git commit -m "Initial: Smart Product Hub MVP"
git branch -M main
git remote add origin https://github.com/karti479/smart-product-hub.git
git push -u origin main
```

**Then:**
1. Create repo on GitHub: https://github.com/new
2. Come back and push
3. Verify: https://github.com/karti479/smart-product-hub

---

## 🎓 Understand the Project

### RAG (Retrieval-Augmented Generation)
- Your docs → Vector embeddings → Store in Chroma
- User search → Find relevant docs → Pass to Claude → Get answer with sources

### MCP (Model Context Protocol)
- Connect to Slack, Notion, Files
- Fetch data from multiple sources
- One API, many integrations

### Architecture
```
Frontend (React) 
    ↓ (HTTP)
Backend (FastAPI)
    ↓
RAG Engine + MCP Servers
    ↓
Claude AI + Vector DB
```

---

## 📚 Documentation

| Doc | What to Read |
|-----|--------|
| `README.md` | Project overview |
| `QUICKSTART.md` | 10-min setup |
| `docs/ARCHITECTURE.md` | How it works |
| `docs/PRODUCT_REQUIREMENTS.md` | **For interviews!** ⭐ |
| `docs/API.md` | API reference |
| `PUBLIC_ACCESS.md` | Share with others |
| `GITHUB_PUSH.md` | Push to GitHub |

---

## 🎯 Interview Prep

**Before interviews, practice:**

1. **Explain the architecture**
   - Read: `docs/ARCHITECTURE.md`
   - Draw it out
   - Explain each component

2. **Show the working app**
   - Start backend & frontend
   - Do a search
   - Show sources

3. **Discuss product thinking**
   - Read: `docs/PRODUCT_REQUIREMENTS.md`
   - Problem statement
   - Market opportunity
   - Pricing strategy

4. **Technical discussion**
   - RAG vs traditional search
   - Why MCP matters
   - How to scale
   - Security considerations

---

## 🔧 Troubleshooting

### "ModuleNotFoundError" (Python)
```powershell
pip install -r requirements.txt
```

### "npm not found"
- Install Node.js: https://nodejs.org/
- Restart PowerShell

### "API key invalid"
- Get key from: https://console.anthropic.com
- Add to `backend/.env`
- Restart backend

### "Port already in use"
```powershell
# Kill processes
lsof -i :8000  # Backend
lsof -i :3000  # Frontend
kill -9 <PID>
```

### "CORS error"
- Check `backend/config.py` has `ALLOWED_ORIGINS = ["*"]`
- Restart backend

---

## 📋 Checklist

- [ ] Backend .env has API key
- [ ] Backend running on 8000
- [ ] Frontend running on 3000
- [ ] Can search and get results
- [ ] Read PRODUCT_REQUIREMENTS.md
- [ ] Ready to push to GitHub
- [ ] Know how to make public

---

## 🚀 Next Steps

1. **Right Now** (5 min)
   - [ ] Get backend running
   - [ ] Get frontend running
   - [ ] Do a test search

2. **Today** (30 min)
   - [ ] Read PRODUCT_REQUIREMENTS.md
   - [ ] Push to GitHub
   - [ ] Share the GitHub link

3. **This Week** (1 hour)
   - [ ] Make it accessible to network
   - [ ] Test with other people
   - [ ] Collect feedback

4. **Before Interviews**
   - [ ] Memorize architecture
   - [ ] Practice demo
   - [ ] Know answers to "why" questions

---

## 🎉 You're Ready!

Your project is complete and professional. It shows:
- ✅ AI/ML knowledge (RAG, embeddings)
- ✅ Full-stack skills (backend, frontend)
- ✅ Product thinking (PRD, research, strategy)
- ✅ Communication (documentation)

**Use in your interviews to:**
1. Show you can identify problems
2. Show you can design solutions  
3. Show you can execute technically
4. Show you understand PM thinking

---

## 💬 Need Help?

- **Setup issues**: Check this file or QUICKSTART.md
- **GitHub problems**: See GITHUB_PUSH.md
- **Making accessible**: See PUBLIC_ACCESS.md
- **Technical questions**: See docs/ folder

---

**Good luck! You've got this! 🚀**

Start with Step 1 above → Get it running → Push to GitHub → Use in interviews

