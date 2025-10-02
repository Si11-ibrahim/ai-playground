# LangChain Feature Showcase Web Application

A comprehensive Flask web application demonstrating various LangChain capabilities integrated with OpenAI's GPT models.

## 🌟 Features

### 1. RAG (Retrieval-Augmented Generation)
- Upload and query documents with AI-powered context retrieval
- Automatic document chunking and vector storage
- Source citation for transparency

### 2. Conversational Memory
- Chat with AI that remembers conversation history
- Session-based memory management
- Natural conversation flow

### 3. LLM Chains & Prompts
- **Translation**: Translate text to multiple languages
- **Summarization**: Create concise summaries of long texts
- **Sentiment Analysis**: Analyze emotional tone with confidence scores

### 4. AI Agent with Tools
- Web search capability using DuckDuckGo
- Calculator tool for mathematical operations
- Autonomous tool selection based on queries

### 5. Creative Story Generation
- Multi-step story creation process
- Genre selection (Fantasy, Sci-Fi, Mystery, etc.)
- Outline generation followed by full story

### 6. Document Upload & Query
- Upload custom documents (.txt files)
- Automatic processing and indexing
- Query uploaded documents via RAG

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Install dependencies:**
```powershell
python -m pip install -r requirements.txt
```

2. **Set up your OpenAI API key:**

Create a `.env` file in the project root:
```
OPENAI_API_KEY=your_api_key_here
```

Or set it as an environment variable:
```powershell
$env:OPENAI_API_KEY="your_api_key_here"
```

3. **Ensure sample document exists:**

The app uses `sample_document.txt` for initial RAG demonstration. Make sure this file exists in the project root.

### Running the Application

```powershell
python app.py
```

The application will start on `http://localhost:5000`

Open your browser and navigate to the URL to access the interactive interface.

## 📂 Project Structure

```
langchain/
├── app.py                  # Main Flask application
├── templates/
│   └── index.html         # Web interface
├── static/
│   ├── style.css          # Styling
│   └── script.js          # Frontend logic
├── requirements.txt       # Python dependencies
├── sample_document.txt    # Sample document for RAG
├── .env                   # API keys (create this)
└── README_WEBAPP.md       # This file
```

## 🎯 Usage Examples

### RAG Query
1. Navigate to the "RAG" tab
2. Enter a question about the document
3. View AI-generated answer with source citations

### Conversation
1. Navigate to the "Conversation" tab
2. Type messages and press Enter or click Send
3. AI remembers context from previous messages
4. Click "Clear" to reset conversation history

### Translation
1. Navigate to the "Chains" tab
2. Enter text in the Translation section
3. Select target language
4. Click "Translate"

### AI Agent
1. Navigate to the "Agent" tab
2. Ask questions requiring web search or calculations
3. Examples:
   - "What's the latest news about AI?"
   - "Calculate 15 * 234 + 89"

### Story Generation
1. Navigate to the "Creative" tab
2. Enter a story topic
3. Select a genre
4. Click "Generate Story"
5. View outline and full story

### Document Upload
1. Navigate to the "Upload" tab
2. Select a .txt file
3. Click "Upload & Process"
4. Query the document in the RAG tab

## 🔧 API Endpoints

- `POST /api/rag/query` - Query documents with RAG
- `POST /api/conversation/chat` - Send chat message
- `POST /api/conversation/clear` - Clear conversation history
- `POST /api/chain/translate` - Translate text
- `POST /api/chain/summarize` - Summarize text
- `POST /api/chain/sentiment` - Analyze sentiment
- `POST /api/agent/search` - Query AI agent
- `POST /api/creative/story` - Generate story
- `POST /api/document/upload` - Upload document
- `GET /api/health` - Health check

## 🎨 Technologies Used

- **Backend**: Flask, LangChain, OpenAI API
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Vector Store**: FAISS
- **LLM**: GPT-3.5-turbo
- **Tools**: DuckDuckGo Search

## 📝 Notes

- The app uses GPT-3.5-turbo by default for cost efficiency
- You can modify the model in `app.py` (line 48) to use GPT-4 or other models
- Vector store is stored in memory and resets on app restart
- For production, consider using persistent vector storage

## 🐛 Troubleshooting

**"Module not found" errors:**
```powershell
python -m pip install -r requirements.txt
```

**"OPENAI_API_KEY not set" error:**
- Create `.env` file with your API key
- Or set environment variable

**RAG not working:**
- Ensure `sample_document.txt` exists
- Check OpenAI API key is valid
- Verify internet connection

**Agent search failing:**
- DuckDuckGo search may be rate-limited
- Try again after a few seconds

## 🚀 Future Enhancements

- [ ] Add support for PDF documents
- [ ] Implement persistent vector storage (ChromaDB/Pinecone)
- [ ] Add more agent tools (Wikipedia, Weather, etc.)
- [ ] User authentication and session management
- [ ] Export conversation history
- [ ] Support for multiple document collections
- [ ] Add streaming responses for better UX

## 📄 License

MIT License - Feel free to use and modify

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

**Built with ❤️ using LangChain and OpenAI**
