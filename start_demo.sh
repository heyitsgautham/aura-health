#!/bin/bash

# Aura Health - Quick Start Demo Script
# This script starts the API server and opens the frontend

echo "=========================================="
echo "🏥 Aura Health - Advanced RAG Demo"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Ollama is running
echo "Checking Ollama status..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Ollama is running${NC}"
else
    echo -e "${RED}✗ Ollama is not running${NC}"
    echo "Please start Ollama: ollama serve"
    exit 1
fi

# Check if documents are indexed
if [ -d "chroma_persist" ]; then
    echo -e "${GREEN}✓ Documents indexed${NC}"
else
    echo -e "${YELLOW}⚠ Documents not indexed${NC}"
    echo "Running indexing script..."
    python index_docs.py
fi

echo ""
echo "=========================================="
echo "Starting API Server..."
echo "=========================================="
echo -e "${YELLOW}The API will run on http://localhost:8000${NC}"
echo -e "${YELLOW}Frontend will open in your browser${NC}"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start API server in background
uvicorn main:app --reload --port 8000 &
API_PID=$!

# Wait for API to start
sleep 3

# Open frontend
echo ""
echo "Opening frontend..."
open frontend/index.html

echo ""
echo "=========================================="
echo -e "${GREEN}✓ Demo Ready!${NC}"
echo "=========================================="
echo ""
echo "📖 Demo Guide:"
echo "   1. Select 'Medical Professional' role"
echo "   2. Choose a RAG technique (left sidebar)"
echo "   3. Try the demo queries or enter your own"
echo "   4. Compare different techniques with same query"
echo ""
echo "Available Techniques:"
echo "   ⚡ Ensemble (Recommended)"
echo "   🎯 Basic (Fastest)"
echo "   🔄 Decomposition (Multi-part questions)"
echo "   🔀 RAG-Fusion (Synonyms)"
echo "   🎚️ Adaptive (Auto-adjust)"
echo "   🔥 FLARE (Most thorough)"
echo ""
echo "API Docs: http://localhost:8000/docs"
echo "Frontend Demo Guide: frontend/DEMO_GUIDE.md"
echo ""
echo "Press Ctrl+C to stop the demo..."
echo ""

# Wait for user to stop
wait $API_PID
