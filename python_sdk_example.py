#!/usr/bin/env python3
"""
Claude SDK Python Example - Headless Integration
"""

import json
import subprocess
from pathlib import Path


class ClaudeHeadlessClient:
    """Simple wrapper for Claude headless mode operations"""
    
    def __init__(self):
        self.claude_cmd = "claude"
    
    def execute_prompt(self, prompt, output_format="json"):
        """Execute a prompt in headless mode"""
        cmd = [
            self.claude_cmd,
            "-p", prompt,
            "--output-format", output_format
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            if output_format == "json":
                return json.loads(result.stdout)
            return result.stdout
            
        except subprocess.CalledProcessError as e:
            print(f"Error executing Claude: {e.stderr}")
            return None
    
    def analyze_code(self, file_path):
        """Analyze a code file for issues"""
        prompt = f"""Analyze the code in {file_path} for:
        1. Bugs and potential issues
        2. Performance improvements
        3. Code style and best practices
        Provide specific line numbers and suggestions."""
        
        return self.execute_prompt(prompt, "stream-json")
    
    def generate_tests(self, module_path):
        """Generate unit tests for a module"""
        prompt = f"""Generate comprehensive unit tests for the module at {module_path}.
        Include edge cases and error handling tests.
        Use pytest framework."""
        
        return self.execute_prompt(prompt)
    
    def refactor_code(self, file_path, target):
        """Suggest refactoring for better code quality"""
        prompt = f"""Refactor the code in {file_path} to {target}.
        Maintain functionality while improving readability and performance."""
        
        return self.execute_prompt(prompt)


def main():
    """Example usage of Claude headless client"""
    client = ClaudeHeadlessClient()
    
    # Example 1: Simple calculation
    print("Example 1: Simple calculation")
    result = client.execute_prompt("What is the factorial of 10?")
    print(f"Result: {result}\n")
    
    # Example 2: Code analysis (if Python files exist)
    python_files = list(Path(".").glob("*.py"))
    if python_files:
        print(f"Example 2: Analyzing {python_files[0]}")
        analysis = client.analyze_code(str(python_files[0]))
        print(f"Analysis: {analysis}\n")
    
    # Example 3: Generate documentation
    print("Example 3: Generate documentation")
    doc_result = client.execute_prompt(
        "Generate a README template for a Python project with sections for installation, usage, and contributing"
    )
    print(f"Documentation: {doc_result}\n")


if __name__ == "__main__":
    main()