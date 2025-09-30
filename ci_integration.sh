#!/bin/bash

# CI/CD integration script for automated testing and documentation

echo "=== CI/CD Integration Script ==="

# Function to check test coverage
check_test_coverage() {
    echo "Checking test coverage..."
    claude -p "Analyze the test coverage in this project. List any untested functions or modules." \
        --output-format json
}

# Function to generate documentation
generate_docs() {
    echo "Generating documentation..."
    claude -p "Generate API documentation for all public functions in the src/ directory. Format as Markdown." \
        --output-format stream-json > api_docs.md
}

# Function to check for security issues
security_scan() {
    echo "Running security scan..."
    claude -p "Scan for security vulnerabilities including:
    - Hardcoded credentials
    - SQL injection risks
    - XSS vulnerabilities
    - Insecure dependencies
    Report findings with severity and remediation suggestions." \
        --output-format json
}

# Run all checks
case "$1" in
    test)
        check_test_coverage
        ;;
    docs)
        generate_docs
        ;;
    security)
        security_scan
        ;;
    all)
        check_test_coverage
        generate_docs
        security_scan
        ;;
    *)
        echo "Usage: ./ci_integration.sh [test|docs|security|all]"
        exit 1
        ;;
esac