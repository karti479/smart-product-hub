#!/bin/bash
# Smart Product Hub - Complete Startup Script
# Starts backend and frontend in separate terminals

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "🚀 Smart Product Knowledge Hub"
echo "Project Directory: $PROJECT_DIR"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo -e "\n${BLUE}Checking prerequisites...${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${YELLOW}❌ Python 3 not found${NC}"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo -e "${YELLOW}❌ Node.js not found${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python$(python3 --version | cut -d' ' -f2) found${NC}"
echo -e "${GREEN}✓ Node $(node --version | cut -d'v' -f2) found${NC}"

# Setup backend
echo -e "\n${BLUE}Setting up backend...${NC}"
cd "$PROJECT_DIR/backend"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    source venv/Scripts/activate
fi

# Install dependencies
pip install -q -r requirements.txt

# Check .env file
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${YELLOW}⚠️  Created .env file - please add ANTHROPIC_API_KEY${NC}"
    read -p "Enter your ANTHROPIC_API_KEY: " api_key
    sed -i "s/your-anthropic-api-key-here/$api_key/" .env
fi

# Start backend
echo -e "\n${GREEN}Starting backend on http://0.0.0.0:8000${NC}"
python -m uvicorn main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Setup frontend
echo -e "\n${BLUE}Setting up frontend...${NC}"
cd "$PROJECT_DIR/frontend"

if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi

# Start frontend
echo -e "\n${GREEN}Starting frontend on http://localhost:3000${NC}"
npm start &
FRONTEND_PID=$!

echo -e "\n${GREEN}✓ Both services started!${NC}"
echo -e "${BLUE}Frontend: http://localhost:3000${NC}"
echo -e "${BLUE}Backend API: http://0.0.0.0:8000${NC}"
echo -e "${BLUE}API Docs: http://localhost:8000/docs${NC}"

# Cleanup on exit
trap "kill $BACKEND_PID $FRONTEND_PID" EXIT

wait
