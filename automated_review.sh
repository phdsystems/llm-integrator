#!/bin/bash

# Automated code review script using Claude headless mode

REVIEW_FILE="$1"

if [ -z "$REVIEW_FILE" ]; then
    echo "Usage: ./automated_review.sh <file_to_review>"
    exit 1
fi

echo "Reviewing file: $REVIEW_FILE"

# Run Claude to review the code
claude -p "Review this code file for:
1. Security vulnerabilities
2. Performance issues
3. Code quality and best practices
4. Potential bugs

File to review: $REVIEW_FILE

Provide a structured analysis with severity levels (high/medium/low)." \
--output-format stream-json