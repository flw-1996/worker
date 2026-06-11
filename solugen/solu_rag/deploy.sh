#!/bin/bash
# Deploy vector store service script

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "Deploying vector store service..."
echo "Project root: $PROJECT_ROOT"
echo "Service directory: $SCRIPT_DIR"

# Check Python environment
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 not found"
    exit 1
fi

# Install dependencies
echo "Installing dependencies..."
cd "$SCRIPT_DIR"
pip3 install -r requirements.txt

# Set execution permissions
echo "Setting script execution permissions..."
chmod +x start_service.sh
chmod +x deploy.sh

# Check configuration file
CONFIG_FILE="$SCRIPT_DIR/config/solugen.json"
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: Configuration file not found: $CONFIG_FILE"
    exit 1
fi

echo "Checking configuration file..."
if ! python3 -c "import json; json.load(open('$CONFIG_FILE'))"; then
    echo "Error: Configuration file format incorrect"
    exit 1
fi

# Test service startup
echo "Testing service startup..."
python3 -c "
import sys
sys.path.append('$SCRIPT_DIR')
from vector_service import app
print('✓ Service module imported successfully')
"

echo ""
echo "Deployment completed!"
echo ""
echo "Start service:"
echo "  ./start_service.sh"
echo ""
echo "Test service:"
echo "  python3 test_service.py --wait 5"
echo ""
echo "API documentation:"
echo "  http://localhost:8001/docs"