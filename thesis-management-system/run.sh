#!/bin/bash

# Ensure script is executable
chmod +x scripts/orchestrator.py

echo "Detecting Environment..."

# Check for Python
if ! command -v python3 &> /dev/null
then
    echo "[ERROR] Python3 not found. Please install it."
    exit 1
fi

# Run the Python Orchestrator
python3 scripts/orchestrator.py