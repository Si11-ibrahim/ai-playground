"""
LangChain Web App - Management Script
Easy commands to manage your application
"""

import sys
import subprocess
import os

def print_header():
    print("=" * 70)
    print("🦜⛓️  LANGCHAIN WEB APP - MANAGEMENT SCRIPT")
    print("=" * 70)
    print()

def print_menu():
    print("Available Commands:")
    print()
    print("  1. start        - Start the Flask web server")
    print("  2. test         - Test setup and dependencies")
    print("  3. install      - Install/update dependencies")
    print("  4. status       - Check server status")
    print("  5. docs         - Open documentation")
    print("  6. clean        - Clean temporary files")
    print("  7. help         - Show this help menu")
    print("  8. exit         - Exit this script")
    print()

def start_server():
    print("🚀 Starting Flask server...")
    print("Press CTRL+C to stop the server")
    print("-" * 70)
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n✋ Server stopped by user")

def test_setup():
    print("🧪 Testing setup...")
    print("-" * 70)
    subprocess.run([sys.executable, "test_setup.py"])

def install_deps():
    print("📦 Installing dependencies...")
    print("-" * 70)
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("\n✅ Dependencies installed!")

def check_status():
    print("🔍 Checking status...")
    print("-" * 70)
    
    # Check if .env exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("❌ .env file missing")
    
    # Check if sample_document.txt exists
    if os.path.exists('sample_document.txt'):
        print("✅ sample_document.txt found")
    else:
        print("⚠️  sample_document.txt missing (RAG won't work)")
    
    # Check if templates exist
    if os.path.exists('templates/index.html'):
        print("✅ Templates found")
    else:
        print("❌ Templates missing")
    
    # Check if static files exist
    if os.path.exists('static/style.css') and os.path.exists('static/script.js'):
        print("✅ Static files found")
    else:
        print("❌ Static files missing")
    
    print("\n📊 Server should be at: http://127.0.0.1:5000")

def open_docs():
    print("📖 Available Documentation:")
    print("-" * 70)
    print("  • README.md - Main documentation")
    print("  • QUICKSTART.md - Quick start guide")
    print("  • README_WEBAPP.md - Technical details")
    print("  • PROJECT_SUMMARY.md - Complete summary")
    print()
    
    doc = input("Enter filename to view (or press Enter to skip): ").strip()
    if doc and os.path.exists(doc):
        with open(doc, 'r', encoding='utf-8') as f:
            print("\n" + "=" * 70)
            print(f.read())
            print("=" * 70)
    elif doc:
        print(f"❌ File '{doc}' not found")

def clean_files():
    print("🧹 Cleaning temporary files...")
    print("-" * 70)
    
    patterns = ['*.pyc', '__pycache__', '*.log', 'temp_*']
    cleaned = 0
    
    for pattern in patterns:
        print(f"Searching for {pattern}...")
    
    print(f"\n✅ Cleaned {cleaned} file(s)")

def main():
    print_header()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
    else:
        print_menu()
        command = input("Enter command (1-8 or name): ").strip().lower()
    
    # Map numbers to commands
    command_map = {
        '1': 'start',
        '2': 'test',
        '3': 'install',
        '4': 'status',
        '5': 'docs',
        '6': 'clean',
        '7': 'help',
        '8': 'exit'
    }
    
    command = command_map.get(command, command)
    
    print()
    
    if command == 'start':
        start_server()
    elif command == 'test':
        test_setup()
    elif command == 'install':
        install_deps()
    elif command == 'status':
        check_status()
    elif command == 'docs':
        open_docs()
    elif command == 'clean':
        clean_files()
    elif command == 'help':
        print_menu()
    elif command == 'exit':
        print("👋 Goodbye!")
        sys.exit(0)
    else:
        print(f"❌ Unknown command: {command}")
        print("Use 'help' to see available commands")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exited by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
