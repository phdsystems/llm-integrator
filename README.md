# Claude Headless Mode Examples

This directory contains examples of using Claude in headless mode for automation and system integration.

## Quick Start

1. **Basic Usage**
```bash
# Simple prompt
claude -p "What is 2+2?"

# JSON output
claude -p "List Python files" --output-format json

# Streaming JSON
claude --input-format stream-json --output-format stream-json
```

2. **Make scripts executable**
```bash
chmod +x *.sh
chmod +x *.py
```

## Examples Included

### 1. Basic Headless (`basic_headless.sh`)
Simple examples of running Claude without UI.

```bash
./basic_headless.sh
```

### 2. Automated Code Review (`automated_review.sh`)
Review code files for security, performance, and quality issues.

```bash
./automated_review.sh myfile.py
```

### 3. CI/CD Integration (`ci_integration.sh`)
Integration scripts for continuous integration pipelines.

```bash
./ci_integration.sh all  # Run all checks
./ci_integration.sh test  # Test coverage only
./ci_integration.sh docs  # Generate documentation
./ci_integration.sh security  # Security scan
```

### 4. Python SDK Example (`python_sdk_example.py`)
Python wrapper for Claude headless operations.

```bash
python3 python_sdk_example.py
```

### 5. Pre-commit Hook (`pre_commit_hook.sh`)
Git pre-commit hook for automated code review.

```bash
# Install as git hook
cp pre_commit_hook.sh .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

### 6. GitHub Action (`github_action.yml`)
GitHub Actions workflow for automated PR reviews.

Copy to `.github/workflows/` in your repository.

### 7. Streaming Interaction (`stream_interaction.py`)
Advanced streaming and parallel processing examples.

```bash
python3 stream_interaction.py
```

## Common Use Cases

### Automated Testing
```bash
claude -p "Write unit tests for function.py" > tests.py
```

### Documentation Generation
```bash
claude -p "Generate API docs for module.py" --output-format markdown > docs.md
```

### Security Scanning
```bash
claude -p "Scan project for security vulnerabilities" --output-format json | jq '.vulnerabilities'
```

### Code Refactoring
```bash
claude -p "Refactor legacy.py to use modern Python patterns" > refactored.py
```

## Integration Tips

1. **Error Handling**: Always check exit codes and parse output appropriately
2. **Rate Limiting**: Be mindful of API limits when running in CI/CD
3. **Caching**: Cache results where appropriate to reduce API calls
4. **Logging**: Log all automated actions for audit trails
5. **Testing**: Test scripts locally before deploying to production

## Environment Variables

- `CLAUDE_API_KEY`: Your API key for authentication
- `CLAUDE_OUTPUT_DIR`: Directory for saving outputs
- `CLAUDE_LOG_LEVEL`: Logging verbosity (debug, info, warn, error)

## Troubleshooting

- **Authentication Issues**: Ensure `claude auth login` has been run
- **Permission Errors**: Check file permissions and API access rights
- **Timeout Issues**: Increase timeout values for complex operations
- **JSON Parsing**: Use `--output-format json` for machine-readable output

## Next Steps

1. Customize scripts for your specific needs
2. Integrate with your existing CI/CD pipeline
3. Create custom automation workflows
4. Build a UI on top of the streaming API