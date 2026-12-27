#!/bin/bash
# Setup script for codibox examples

echo "=================================="
echo "Codibox Examples Setup"
echo "=================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed!"
    echo "Please install Docker first: https://docs.docker.com/get-docker/"
    exit 1
fi

echo "✅ Docker found"
echo ""

# Check if container exists
if docker ps -a | grep -q sandbox; then
    echo "📦 Container 'sandbox' exists"
    
    # Check if running
    if docker ps | grep -q sandbox; then
        echo "✅ Container is running"
    else
        echo "🔄 Starting container..."
        docker start sandbox
        echo "✅ Container started"
    fi
else
    echo "📦 Creating container 'sandbox'..."
    docker build -t python_sandbox:latest "$(dirname "$0")/../docker" || exit 1
    docker run -d --name sandbox --network none --cap-drop all \
      --pids-limit 124 --tmpfs /tmp:rw,size=124M \
      python_sandbox:latest sleep infinity || exit 1
    echo "✅ Container created"
fi

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "You can now run the examples:"
echo "  python basic_usage.py"
echo "  streamlit run streamlit_chart_generator.py"
echo ""
