#!/bin/bash

# Pre-commit hook for automated code review
# Copy this to .git/hooks/pre-commit and make executable

echo "Running Claude pre-commit checks..."

# Get staged files
STAGED_FILES=$(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(py|js|ts|jsx|tsx)$')

if [ -z "$STAGED_FILES" ]; then
    echo "No code files to review"
    exit 0
fi

# Review each staged file
for file in $STAGED_FILES; do
    echo "Reviewing: $file"
    
    # Run Claude review
    REVIEW_RESULT=$(claude -p "Review this staged file for critical issues only. 
    Check for:
    - Security vulnerabilities
    - Obvious bugs
    - Hardcoded credentials
    File: $file
    
    Reply with 'PASS' if no critical issues, or list critical issues that must be fixed." \
    --output-format json 2>/dev/null)
    
    # Check if review passed
    if [[ ! "$REVIEW_RESULT" =~ "PASS" ]]; then
        echo "Critical issues found in $file:"
        echo "$REVIEW_RESULT"
        echo ""
        echo "Commit blocked. Please fix the issues and try again."
        exit 1
    fi
done

echo "All files passed Claude review!"
exit 0