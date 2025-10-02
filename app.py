"""
LangChain Feature Showcase Web Application
==========================================
A comprehensive Flask web app demonstrating various LangChain capabilities:
- RAG (Retrieval-Augmented Generation)
- Conversational Memory
- LLM Chains
- Prompt Templates
- Agents with Tools
- Document Q&A
"""

from flask import Flask, render_template, request, jsonify, session
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_community.tools import DuckDuckGoSearchRun
import os
import secrets
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Set OpenAI API Key
if not os.environ.get("OPENAI_API_KEY"):
    # Load from config file if exists
    if os.path.exists('.env'):
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('OPENAI_API_KEY='):
                    os.environ["OPENAI_API_KEY"] = line.split('=', 1)[1].strip()

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

# Global vector store for RAG
vector_store = None

# ============================================================================
# Feature 1: RAG (Retrieval-Augmented Generation)
# ============================================================================
# No pre-initialization - documents are uploaded via the web interface

@app.route('/api/rag/query', methods=['POST'])
def rag_query():
    """Handle RAG queries"""
    data = request.json
    query = data.get('query', '')
    
    if not vector_store:
        return jsonify({'error': 'RAG system not initialized'}), 400
    
    # Retrieve relevant documents
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # Create RAG chain
    template = """You are a helpful assistant. Use the following context to answer the question.
    If you don't know the answer, just say you don't know.
    
    Context: {context}
    
    Question: {question}
    
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(template)
    
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
    
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # Get response
    response = chain.invoke(query)
    
    # Get source documents
    docs = retriever.get_relevant_documents(query)
    sources = [{"content": doc.page_content[:200], "metadata": doc.metadata} for doc in docs]
    
    return jsonify({
        'response': response,
        'sources': sources
    })

# ============================================================================
# Feature 2: Conversational Memory
# ============================================================================

conversation_histories = {}

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    """Get or create chat history for a session"""
    if session_id not in conversation_histories:
        conversation_histories[session_id] = ChatMessageHistory()
    return conversation_histories[session_id]

@app.route('/api/conversation/chat', methods=['POST'])
def conversation_chat():
    """Handle conversational chat with memory"""
    data = request.json
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    # Get chat history
    history = get_session_history(session_id)
    
    # Create prompt with history
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant. Have a natural conversation with the user."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    # Create chain
    chain = prompt | llm | StrOutputParser()
    
    # Prepare context with history
    messages = []
    for msg in history.messages:
        messages.append(msg)
    
    # Get response
    response = chain.invoke({"input": message, "history": messages})
    
    # Add to history
    history.add_user_message(message)
    history.add_ai_message(response)
    
    return jsonify({
        'response': response,
        'session_id': session_id
    })

@app.route('/api/conversation/clear', methods=['POST'])
def clear_conversation():
    """Clear conversation memory"""
    data = request.json
    session_id = data.get('session_id', 'default')
    
    if session_id in conversation_histories:
        conversation_histories[session_id].clear()
    
    return jsonify({'status': 'cleared'})

# ============================================================================
# Feature 3: LLM Chains & Prompt Templates
# ============================================================================

@app.route('/api/chain/translate', methods=['POST'])
def chain_translate():
    """Translation chain with custom prompt"""
    data = request.json
    text = data.get('text', '')
    target_language = data.get('language', 'Spanish')
    
    prompt = ChatPromptTemplate.from_template(
        "Translate the following text to {language}. Only provide the translation, no explanations:\n\n{text}"
    )
    
    chain = prompt | llm | StrOutputParser()
    
    result = chain.invoke({"text": text, "language": target_language})
    
    return jsonify({'translation': result})

@app.route('/api/chain/summarize', methods=['POST'])
def chain_summarize():
    """Summarization chain"""
    data = request.json
    text = data.get('text', '')
    
    prompt = ChatPromptTemplate.from_template(
        "Provide a concise summary of the following text in 2-3 sentences:\n\n{text}"
    )
    
    chain = prompt | llm | StrOutputParser()
    
    result = chain.invoke({"text": text})
    
    return jsonify({'summary': result})

@app.route('/api/chain/sentiment', methods=['POST'])
def chain_sentiment():
    """Sentiment analysis chain"""
    data = request.json
    text = data.get('text', '')
    
    prompt = ChatPromptTemplate.from_template(
        """Analyze the sentiment of the following text. 
        Respond with JSON format: {{"sentiment": "positive/negative/neutral", "confidence": 0-1, "explanation": "brief reason"}}
        
        Text: {text}"""
    )
    
    chain = prompt | llm | StrOutputParser()
    
    result = chain.invoke({"text": text})
    
    try:
        # Try to parse as JSON
        result_json = json.loads(result)
        return jsonify(result_json)
    except:
        return jsonify({'result': result})

# ============================================================================
# Feature 4: Agents with Tools
# ============================================================================

@app.route('/api/agent/search', methods=['POST'])
def agent_search():
    """Agent with web search and calculator"""
    data = request.json
    query = data.get('query', '')
    
    try:
        # Check if it's a calculation request
        if any(op in query.lower() for op in ['calculate', 'compute', '+', '-', '*', '/', '=']):
            # Extract mathematical expression
            import re
            # Try to find and evaluate mathematical expressions
            math_patterns = [
                r'(\d+\s*[\+\-\*/]\s*\d+(?:\s*[\+\-\*/]\s*\d+)*)',
                r'calculate\s+(.+)',
                r'compute\s+(.+)',
            ]
            
            for pattern in math_patterns:
                match = re.search(pattern, query)
                if match:
                    try:
                        expr = match.group(1) if match.lastindex else match.group(0)
                        # Clean expression
                        expr = expr.replace('x', '*').replace('X', '*')
                        result = eval(expr)
                        return jsonify({
                            'response': f"The calculation result is: {result}"
                        })
                    except:
                        pass
        
        # Use web search for other queries
        try:
            search = DuckDuckGoSearchRun()
            search_result = search.run(query)
            
            # Use LLM to format the search results
            prompt = ChatPromptTemplate.from_template(
                """Based on the following search results, provide a concise and helpful answer to the question.
                
                Question: {question}
                
                Search Results: {results}
                
                Answer:"""
            )
            
            chain = prompt | llm | StrOutputParser()
            response = chain.invoke({"question": query, "results": search_result})
            
            return jsonify({'response': response})
        except Exception as search_error:
            # Fallback to direct LLM if search fails
            prompt = ChatPromptTemplate.from_template(
                "Answer the following question to the best of your ability: {question}"
            )
            chain = prompt | llm | StrOutputParser()
            response = chain.invoke({"question": query})
            return jsonify({
                'response': response,
                'note': 'Search unavailable, using LLM knowledge'
            })
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Feature 5: Custom Chain - Story Generator
# ============================================================================

@app.route('/api/creative/story', methods=['POST'])
def generate_story():
    """Multi-step story generation chain"""
    data = request.json
    topic = data.get('topic', '')
    genre = data.get('genre', 'fantasy')
    
    # Step 1: Generate outline
    outline_prompt = ChatPromptTemplate.from_template(
        "Create a 3-point story outline for a {genre} story about: {topic}"
    )
    outline_chain = outline_prompt | llm | StrOutputParser()
    outline = outline_chain.invoke({"genre": genre, "topic": topic})
    
    # Step 2: Generate full story
    story_prompt = ChatPromptTemplate.from_template(
        """Based on this outline, write a creative {genre} short story (3-4 paragraphs):
        
        Outline:
        {outline}
        
        Story:"""
    )
    story_chain = story_prompt | llm | StrOutputParser()
    story = story_chain.invoke({"genre": genre, "outline": outline})
    
    return jsonify({
        'outline': outline,
        'story': story
    })

# ============================================================================
# Feature 6: Document Upload & Query
# ============================================================================

@app.route('/api/document/upload', methods=['POST'])
def upload_document():
    """Upload and process a document for RAG (supports .txt and .pdf)"""
    global vector_store
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Check file extension
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in ['.txt', '.pdf']:
        return jsonify({'error': 'Only .txt and .pdf files are supported'}), 400
    
    # Save file temporarily
    temp_path = f"temp_{file.filename}"
    file.save(temp_path)
    
    try:
        # Load document based on file type
        if file_ext == '.pdf':
            loader = PyPDFLoader(temp_path)
        else:
            loader = TextLoader(temp_path, encoding='utf-8')
        
        documents = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)
        
        # Create/update vector store
        embeddings = OpenAIEmbeddings()
        if vector_store is None:
            vector_store = FAISS.from_documents(chunks, embeddings)
        else:
            new_store = FAISS.from_documents(chunks, embeddings)
            vector_store.merge_from(new_store)
        
        # Clean up
        os.remove(temp_path)
        
        return jsonify({
            'status': 'success',
            'chunks': len(chunks),
            'filename': file.filename
        })
    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Routes
# ============================================================================

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'rag_initialized': vector_store is not None
    })

# ============================================================================
# Main
# ============================================================================

if __name__ == '__main__':
    print("=" * 60)
    print("LangChain Feature Showcase Web App")
    print("=" * 60)
    print("Starting server on http://localhost:5000")
    print("Features available:")
    print("  1. RAG (Retrieval-Augmented Generation)")
    print("  2. Conversational Memory")
    print("  3. LLM Chains (Translation, Summarization, Sentiment)")
    print("  4. Agents with Tools (Web Search, Calculator)")
    print("  5. Creative Story Generation")
    print("=" * 60)
    print("💡 Tip: Upload documents in the RAG tab to get started!")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
