#!/bin/bash

# Basic headless mode example - run Claude without UI

echo "=== Basic Headless Example ==="
echo "Running Claude to analyze Python files..."

# Simple prompt execution
claude -p "List all Python files in the current directory"

# With specific output format
echo -e "\n=== JSON Output Example ==="
claude -p "What is 2+2?" --output-format json

# Analyzing code
echo -e "\n=== Code Analysis Example ==="
claude -p "Find all TODO comments in Python files" --output-format stream-json