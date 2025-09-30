#!/usr/bin/env python3
"""
Advanced streaming interaction with Claude headless mode
Useful for building custom UIs or integrating with other systems
"""

import json
import subprocess
import threading
import queue
import time


class ClaudeStreamingClient:
    """Handle streaming interactions with Claude"""
    
    def __init__(self):
        self.process = None
        self.output_queue = queue.Queue()
        self.is_running = False
    
    def start_session(self):
        """Start a Claude streaming session"""
        self.process = subprocess.Popen(
            ["claude", "--input-format", "stream-json", "--output-format", "stream-json"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        
        self.is_running = True
        
        # Start thread to read output
        output_thread = threading.Thread(target=self._read_output)
        output_thread.daemon = True
        output_thread.start()
        
        return self
    
    def _read_output(self):
        """Read output from Claude process"""
        while self.is_running:
            if self.process and self.process.stdout:
                line = self.process.stdout.readline()
                if line:
                    try:
                        data = json.loads(line.strip())
                        self.output_queue.put(data)
                    except json.JSONDecodeError:
                        # Handle non-JSON output
                        self.output_queue.put({"type": "raw", "content": line.strip()})
    
    def send_command(self, command):
        """Send a command to Claude"""
        if not self.process or not self.process.stdin:
            raise RuntimeError("Session not started")
        
        json_command = json.dumps({"command": command}) + "\n"
        self.process.stdin.write(json_command)
        self.process.stdin.flush()
    
    def get_output(self, timeout=1):
        """Get output from the queue"""
        outputs = []
        deadline = time.time() + timeout
        
        while time.time() < deadline:
            try:
                output = self.output_queue.get(timeout=0.1)
                outputs.append(output)
            except queue.Empty:
                if outputs:  # Return if we've collected some output
                    break
        
        return outputs
    
    def stop_session(self):
        """Stop the Claude session"""
        self.is_running = False
        if self.process:
            self.process.terminate()
            self.process.wait()


def example_interactive_session():
    """Example of interactive streaming session"""
    client = ClaudeStreamingClient()
    
    try:
        print("Starting Claude streaming session...")
        client.start_session()
        time.sleep(1)  # Wait for session to initialize
        
        # Send multiple commands
        commands = [
            "List all Python files in the current directory",
            "What is the current date?",
            "Generate a simple hello world function"
        ]
        
        for cmd in commands:
            print(f"\nSending: {cmd}")
            client.send_command(cmd)
            
            # Get and display output
            outputs = client.get_output(timeout=3)
            for output in outputs:
                print(f"Response: {json.dumps(output, indent=2)}")
            
            time.sleep(1)  # Brief pause between commands
    
    finally:
        print("\nStopping session...")
        client.stop_session()


def example_parallel_processing():
    """Example of running multiple Claude instances in parallel"""
    import concurrent.futures
    
    def analyze_file(file_path):
        """Analyze a single file with Claude"""
        cmd = [
            "claude", "-p",
            f"Analyze {file_path} for code quality issues",
            "--output-format", "json"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        return {
            "file": file_path,
            "analysis": json.loads(result.stdout) if result.stdout else None
        }
    
    # Files to analyze
    files = ["example1.py", "example2.py", "example3.py"]
    
    # Analyze files in parallel
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(analyze_file, files))
    
    print("Parallel analysis results:")
    for result in results:
        print(f"File: {result['file']}")
        print(f"Analysis: {result['analysis']}\n")


if __name__ == "__main__":
    print("=== Interactive Streaming Example ===")
    example_interactive_session()
    
    print("\n=== Parallel Processing Example ===")
    # Uncomment to run if you have example files
    # example_parallel_processing()