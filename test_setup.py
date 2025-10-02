"""
Quick test script to verify the app setup
"""
import sys

print("Testing imports...")

try:
    from flask import Flask
    print("✓ Flask")
except ImportError as e:
    print(f"✗ Flask: {e}")
    
try:
    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
    print("✓ LangChain OpenAI")
except ImportError as e:
    print(f"✗ LangChain OpenAI: {e}")

try:
    from langchain_community.vectorstores import FAISS
    print("✓ FAISS")
except ImportError as e:
    print(f"✗ FAISS: {e}")

try:
    from langchain_community.tools import DuckDuckGoSearchRun
    print("✓ DuckDuckGo Search")
except ImportError as e:
    print(f"✗ DuckDuckGo Search: {e}")

try:
    import os
    if os.path.exists('.env'):
        print("✓ .env file found")
        with open('.env', 'r') as f:
            has_key = any('OPENAI_API_KEY' in line for line in f)
            if has_key:
                print("✓ OPENAI_API_KEY configured")
            else:
                print("✗ OPENAI_API_KEY not found in .env")
    else:
        print("⚠ .env file not found (optional)")
        
    if os.path.exists('sample_document.txt'):
        print("✓ sample_document.txt found")
    else:
        print("⚠ sample_document.txt not found (RAG won't initialize)")
        
except Exception as e:
    print(f"Error checking files: {e}")

print("\nAll checks complete! Run 'python app.py' to start the server.")
