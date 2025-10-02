"""
Architecture Diagram Generator for LangChain Web App
This creates a visual representation of the system architecture
"""

architecture_diagram = """
╔══════════════════════════════════════════════════════════════════════════╗
║                    LANGCHAIN FEATURE SHOWCASE WEB APP                    ║
║                          System Architecture                             ║
╚══════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────┐
│                            USER INTERFACE                                │
│                                                                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │   RAG    │  │   Chat   │  │  Chains  │  │  Agent   │  │ Creative │ │
│  │   Tab    │  │   Tab    │  │   Tab    │  │   Tab    │  │   Tab    │ │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘ │
│       │             │             │             │             │        │
│       └─────────────┴─────────────┴─────────────┴─────────────┘        │
│                              │                                          │
│                         JavaScript                                      │
│                        (script.js)                                      │
└──────────────────────────────┬───────────────────────────────────────┘
                               │
                          HTTP/JSON
                               │
┌──────────────────────────────▼───────────────────────────────────────┐
│                        FLASK WEB SERVER                               │
│                            (app.py)                                   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────────┐ │
│  │                    API ENDPOINTS                                 │ │
│  │  /api/rag/query  /api/conversation/chat  /api/chain/*          │ │
│  │  /api/agent/search  /api/creative/story  /api/document/upload  │ │
│  └─────────────────────────────────────────────────────────────────┘ │
│                               │                                       │
└───────────────────────────────┼───────────────────────────────────────┘
                                │
                    ┌───────────┴───────────┐
                    │                       │
┌───────────────────▼────────┐  ┌──────────▼──────────────────────────┐
│   LANGCHAIN COMPONENTS     │  │     SESSION MANAGEMENT              │
│                            │  │                                     │
│  ┌──────────────────────┐  │  │  ┌──────────────────────────────┐ │
│  │ Document Loaders     │  │  │  │ Conversation Histories       │ │
│  │ - TextLoader         │  │  │  │ - ChatMessageHistory         │ │
│  │ - File Processing    │  │  │  │ - Session IDs                │ │
│  └──────────────────────┘  │  │  └──────────────────────────────┘ │
│                            │  │                                     │
│  ┌──────────────────────┐  │  └─────────────────────────────────────┘
│  │ Text Splitters       │  │
│  │ - Chunking           │  │
│  │ - Overlap            │  │
│  └──────────────────────┘  │
│                            │
│  ┌──────────────────────┐  │
│  │ Prompt Templates     │  │
│  │ - ChatPromptTemplate │  │
│  │ - Custom Prompts     │  │
│  └──────────────────────┘  │
│                            │
│  ┌──────────────────────┐  │
│  │ Output Parsers       │  │
│  │ - StrOutputParser    │  │
│  └──────────────────────┘  │
│                            │
│  ┌──────────────────────┐  │
│  │ Chains               │  │
│  │ - RAG Chain          │  │
│  │ - Translation Chain  │  │
│  │ - Summary Chain      │  │
│  │ - Sentiment Chain    │  │
│  └──────────────────────┘  │
│                            │
└────────────┬───────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼─────────┐  ┌───▼─────────────────┐
│ FAISS Store │  │  External Tools     │
│             │  │                     │
│ - Vectors   │  │ - DuckDuckGo Search │
│ - Embeddings│  │ - Calculator        │
│ - Retrieval │  │                     │
└─────────────┘  └─────────────────────┘
    │
    │
┌───▼──────────────────────────────────┐
│         OPENAI API                   │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  GPT-3.5-turbo                 │ │
│  │  - Text Generation             │ │
│  │  - Embeddings (OpenAIEmbedding)│ │
│  └────────────────────────────────┘ │
└──────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════════
                            DATA FLOW EXAMPLES
═══════════════════════════════════════════════════════════════════════════

1. RAG QUERY FLOW:
   User → Frontend → /api/rag/query → Vector Store Retrieval → 
   Context + Query → LLM → Response → Frontend → User

2. CONVERSATION FLOW:
   User → Frontend → /api/conversation/chat → Load History → 
   History + Message → LLM → Response → Save to History → Frontend → User

3. TRANSLATION FLOW:
   User → Frontend → /api/chain/translate → Prompt Template → 
   LLM → Translated Text → Frontend → User

4. AGENT FLOW:
   User → Frontend → /api/agent/search → Detect Query Type → 
   Select Tool (Search/Calculator) → Execute Tool → 
   LLM Format → Frontend → User

5. STORY GENERATION FLOW:
   User → Frontend → /api/creative/story → 
   Step 1: Generate Outline → Step 2: Generate Story → 
   Frontend → User

6. DOCUMENT UPLOAD FLOW:
   User → Frontend → /api/document/upload → Process File → 
   Split → Create Embeddings → Store in FAISS → 
   Confirmation → Frontend → User

═══════════════════════════════════════════════════════════════════════════
                         TECHNOLOGY STACK
═══════════════════════════════════════════════════════════════════════════

Frontend:
  • HTML5 - Structure
  • CSS3 - Styling (Gradients, Animations, Responsive)
  • JavaScript - Logic (Vanilla, no frameworks)

Backend:
  • Python 3.11
  • Flask - Web framework
  • LangChain - AI orchestration
  • FAISS - Vector database

AI/ML:
  • OpenAI GPT-3.5-turbo - Language model
  • OpenAI Embeddings - Vector embeddings
  • DuckDuckGo Search - Web search

═══════════════════════════════════════════════════════════════════════════
                        SECURITY LAYERS
═══════════════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────┐
│ 1. API Key Protection (.env)           │
│    └─ Never exposed to frontend        │
└─────────────────────────────────────────┘
           │
┌──────────▼──────────────────────────────┐
│ 2. File Upload Validation              │
│    └─ Only .txt files allowed           │
└─────────────────────────────────────────┘
           │
┌──────────▼──────────────────────────────┐
│ 3. Session Isolation                    │
│    └─ Each user gets unique session     │
└─────────────────────────────────────────┘
           │
┌──────────▼──────────────────────────────┐
│ 4. Error Handling                       │
│    └─ No sensitive info in errors       │
└─────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════
"""

print(architecture_diagram)

# Save to file
with open('ARCHITECTURE.txt', 'w', encoding='utf-8') as f:
    f.write(architecture_diagram)

print("\n✅ Architecture diagram saved to ARCHITECTURE.txt")
