# GitHub Setup Guide

## Prerequisites

1. **Git installed** - Download from [git-scm.com](https://git-scm.com)
2. **GitHub account** - Sign up at [github.com](https://github.com)

---

## Step 1: Configure Git

```bash
# Set your name and email
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify configuration
git config --global --list
```

---

## Step 2: Initialize Repository Locally

```bash
# Navigate to project directory
cd smart-product-hub

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Smart Product Knowledge Hub MVP

- RAG pipeline with LangChain and Claude
- FastAPI backend with multiple endpoints
- React frontend with search interface
- MCP integration for Slack, Notion, Files
- Comprehensive documentation
- Ready for user testing"
```

---

## Step 3: Create Repository on GitHub

1. **Go to GitHub**
   - Visit https://github.com/new
   - Sign in if not already logged in

2. **Repository Details**
   - **Repository name**: `smart-product-hub`
   - **Description**: "AI-powered knowledge retrieval system for Product Managers using RAG and MCP"
   - **Visibility**: Public (for portfolio)
   - **Initialize repository**: ❌ No (we already have files)

3. **Click "Create repository"**

---

## Step 4: Connect Local to Remote

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/smart-product-hub.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

---

## Step 5: Verify on GitHub

Visit `https://github.com/YOUR_USERNAME/smart-product-hub`

You should see:
- ✅ All files uploaded
- ✅ README displayed
- ✅ Commit history
- ✅ Code browsable

---

## Step 6: Add GitHub Features (Optional but Recommended)

### Add Topics
In GitHub repository Settings → Topics:
- `ai`
- `rag`
- `product-management`
- `retrieval-augmented-generation`
- `mcp`
- `fastapi`
- `react`

### Enable GitHub Pages (for documentation)
Settings → Pages → Source: `main` → Folder: `/docs`

### Create GitHub Actions Workflow
```bash
# Create workflow directory
mkdir -p .github/workflows

# File: .github/workflows/tests.yml
```

---

## Command Reference

### Quick Setup Script
```bash
#!/bin/bash
cd smart-product-hub
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
git add .
git commit -m "Initial commit: Smart Product Knowledge Hub MVP"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-product-hub.git
git push -u origin main
echo "✅ Pushed to GitHub successfully!"
```

Save as `setup_github.sh` and run: `bash setup_github.sh`

### Useful Git Commands
```bash
# Check status
git status

# View commits
git log --oneline

# Create feature branch
git checkout -b feature/my-feature

# Push feature branch
git push -u origin feature/my-feature

# Create Pull Request (on GitHub)
# Then merge to main

# Delete local branch
git branch -d feature/my-feature
```

---

## Future Commits

### After Making Changes
```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat(search): add advanced filtering

- Added date range filters
- Added document type filter
- Updated API endpoint"

# Push to GitHub
git push origin main
```

### Commit Types (Conventional Commits)
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Code style
- `refactor:` Refactoring
- `test:` Tests
- `chore:` Maintenance

---

## Portfolio Tips

### Make Your Repository Stand Out

1. **Pin Repository**
   - GitHub profile → Repositories → Pin to profile
   - Shows up prominently on your profile

2. **Write Great Commit Messages**
   - First commit: Include problem statement and solution
   - Subsequent: Use conventional commits

3. **Update README Regularly**
   - Add metrics: users, features, performance
   - Keep docs current

4. **Showcase in Portfolio**
   - Link from portfolio website
   - Include in LinkedIn
   - Mention in PM interviews

5. **Highlight Key Features**
   - Add badges (build status, license, etc.)
   - Screenshot of UI
   - Demo video

---

## Troubleshooting

### "fatal: not a git repository"
```bash
# Initialize git in current directory
git init
```

### "fatal: remote already exists"
```bash
# Remove existing remote
git remote remove origin

# Add correct remote
git remote add origin https://github.com/username/repo.git
```

### "permission denied (publickey)"
```bash
# Generate SSH key if needed
ssh-keygen -t ed25519 -C "your.email@example.com"

# Add SSH key to GitHub Settings → SSH and GPG keys

# Use SSH URL instead of HTTPS
git remote set-url origin git@github.com:username/repo.git
```

---

## What Employers See

When someone visits your GitHub repository, they evaluate:

✅ **Code Quality**
- Clean, readable code
- Type hints and documentation
- Proper error handling

✅ **Project Scope**
- Full-stack project (backend + frontend)
- Production-ready patterns
- Scalable architecture

✅ **Documentation**
- Clear README
- Architecture diagrams
- API documentation
- Setup instructions

✅ **Commit History**
- Regular commits
- Descriptive messages
- Meaningful progression

✅ **PM Skills (Bonus)**
- PRD included
- User research mentioned
- Business metrics considered
- Scalability thinking

---

## Next Steps After Push

1. **Share with Network**
   - LinkedIn: Post about what you built
   - Twitter: Share project details
   - Product communities: Show to peers

2. **Get Feedback**
   - Post to ProductHunt (optional)
   - Ask PMs to test
   - Collect feedback

3. **Iterate**
   - Fix bugs
   - Add features
   - Improve docs

4. **In Interviews**
   - Walk through code
   - Explain architecture decisions
   - Discuss PM thinking in PRODUCT_REQUIREMENTS.md
   - Show RAG + MCP implementation

---

## Success! 🎉

Your Smart Product Knowledge Hub is now publicly visible on GitHub.

**Showcase this in your PM portfolio:**
- Link from portfolio website
- Mention in interviews as "AI-powered tool I built"
- Use as proof of technical execution
- Demonstrate RAG/MCP knowledge
- Show full-stack PM thinking

This project perfectly shows senior PMs who can:
1. Identify real problems
2. Design AI-powered solutions
3. Execute technically
4. Communicate clearly

Good luck with your job search! 🚀

