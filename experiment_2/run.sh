#!/bin/bash
# 3D Model Comparison Tool - Launcher
# Launches both frontend and backend for the 3D STL comparison application

set -e

echo "🚀 Starting 3D Model Comparison Tool..."

# Configuration
BACKEND_DIR="backend"
FRONTEND_DIR="frontend"
BACKEND_PORT=8000
FRONTEND_PORT=5173

cd "$(dirname "$0")"

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo "📋 Checking prerequisites..."
if ! command_exists "uv"; then
    echo "❌ uv not found. Please install uv first."
    echo "   curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

echo "✅ Prerequisites OK"

# Backend setup and launch
echo "🔧 Setting up backend..."
cd "$BACKEND_DIR"

# Install dependencies if needed
if [ ! -d ".venv" ] && [ -f "pyproject.toml" ]; then
    echo "📦 Installing backend dependencies..."
    uv sync
fi

# Create uploads directory if it doesn't exist
mkdir -p uploads

echo "🌐 Starting FastAPI backend on port $BACKEND_PORT..."
cd ..
gnome-terminal -- bash -c "cd $BACKEND_DIR && uv run uvicorn app.main:app --reload --port $BACKEND_PORT; exec bash" &

echo "✅ Backend started in new terminal!"

# Frontend setup and launch
echo "🎨 Setting up frontend..."
cd "$FRONTEND_DIR"

if [ ! -d "node_modules" ] && [ -f "package.json" ]; then
    echo "📦 Installing frontend dependencies..."
    npm install
fi

echo "🌐 Starting React frontend on port $FRONTEND_PORT..."
cd ..
gnome-terminal -- bash -c "cd $FRONTEND_DIR && npm run dev; exec bash" &

echo "✅ Frontend started in new terminal!"

echo ""
echo "🎉 Both services started!"
echo "📍 Backend:  http://localhost:$BACKEND_PORT"
echo "📍 Frontend: http://localhost:$FRONTEND_PORT"
echo ""
echo "📝 Test with the sample STL files in test_models/"
echo "   Upload reference.stl and comparison.stl to test the comparison."
echo ""
echo "Press Ctrl+C in the terminals to stop the services."
