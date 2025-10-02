"""
RAG (Retrieval-Augmented Generation) Example
=============================================
This script demonstrates how to:
1. Load a document from a local file
2. Split it into chunks
3. Create embeddings and store them in a vector database
4. Retrieve relevant context based on a query
5. Generate context-aware responses using an LLM

RAG improves LLM responses by providing relevant context from your documents.
"""

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import os
import getpass
from dotenv import load_dotenv

# ============================================================================
# STEP 1: Set up your OpenAI API Key
# ============================================================================
# Prompt for API key if not already set
load_dotenv()  # Load from .env if available
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY") or getpass.getpass("Enter your OpenAI API Key: ")



# ============================================================================
# STEP 2: Load the Document
# ============================================================================
def load_document(file_path):
    """
    Load a text document from the local file system.
    
    Args:
        file_path: Path to the text file to load
    
    Returns:
        List of Document objects containing the file content
    """
    print(f"Loading document from: {file_path}")

    # TextLoader reads the file and creates Document objects
    loader = TextLoader(file_path, encoding='utf-8')
    documents = loader.load()
    
    print(f"Loaded {len(documents)} document(s)")
    return documents

# ============================================================================
# STEP 3: Split Documents into Chunks
# ============================================================================
def split_documents(documents):
    """
    Split documents into smaller chunks for better retrieval.
    
    Why split? 
    - Embeddings work better on smaller, focused text chunks
    - Allows more precise retrieval of relevant information
    - Fits within context windows of LLMs
    
    Args:
        documents: List of Document objects to split
    
    Returns:
        List of smaller Document chunks
    """
    print("Splitting documents into chunks...")
    
    # RecursiveCharacterTextSplitter intelligently splits text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,        # Maximum characters per chunk
        chunk_overlap=200,      # Overlap between chunks to maintain context
        length_function=len,    # Function to measure chunk size
        separators=["\n\n", "\n", " ", ""]  # Split on paragraphs, then lines, then words
    )
    
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks")
    
    return chunks

# ============================================================================
# STEP 4: Create Vector Store
# ============================================================================
def create_vector_store(chunks):
    """
    Create a vector database from document chunks.
    
    Process:
    1. Convert each text chunk into an embedding (vector representation)
    2. Store embeddings in FAISS (Facebook AI Similarity Search) vector database
    3. This allows fast similarity search for relevant chunks
    
    Args:
        chunks: List of document chunks
    
    Returns:
        FAISS vector store containing the embedded chunks
    """
    print("Creating embeddings and vector store...")
    
    # OpenAIEmbeddings converts text to numerical vectors
    embeddings = OpenAIEmbeddings()
    
    # FAISS creates a searchable index of embeddings
    # Alternative vector stores: Chroma, Pinecone, Weaviate
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    print("Vector store created successfully!")
    return vector_store

# ============================================================================
# STEP 5: Create RAG Chain
# ============================================================================
def create_rag_chain(vector_store):
    """
    Create a RAG chain that retrieves context and generates answers.
    
    The chain workflow (using modern LCEL - LangChain Expression Language):
    1. User asks a question
    2. System retrieves relevant chunks from vector store
    3. Chunks are added as context to the LLM prompt
    4. LLM generates an answer based on the context
    
    Args:
        vector_store: FAISS vector store containing document embeddings
    
    Returns:
        RAG chain ready to answer questions (using LCEL)
    """
    print("Setting up RAG chain...")
    
    # Initialize the LLM (Language Model)
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",  # You can use gpt-4 for better results
        temperature=0  # Lower temperature = more factual, less creative
    )
    
    # Create a retriever from the vector store
    # This will search for the top 3 most relevant chunks
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # Create a custom prompt template using ChatPromptTemplate
    prompt = ChatPromptTemplate.from_template(
        """You are a helpful assistant that answers questions based on the provided context.
        Use the following pieces of context to answer the question at the end. 
        If you don't know the answer based on the context, just say that you don't know, don't try to make up an answer.
        
        Context: {context}
        
        Question: {question}
        
        Answer:"""
    )
    
    # Helper function to format retrieved documents
    def format_docs(docs):
        """Format retrieved documents into a single string."""
        return "\n\n".join(doc.page_content for doc in docs)
    
    # Create the RAG chain using LCEL (LangChain Expression Language)
    # This is the modern way to build chains in LangChain
    # The | operator chains components together
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    print("RAG chain ready!")
    return rag_chain, retriever

# ============================================================================
# STEP 6: Query the RAG System
# ============================================================================
def ask_question(rag_chain, retriever, question):
    """
    Ask a question and get a context-aware answer.
    
    Args:
        rag_chain: The configured RAG chain (LCEL)
        retriever: The retriever to get source documents
        question: The question to ask
    
    Returns:
        String containing the answer
    """
    print(f"\nQuestion: {question}")
    print("-" * 80)
    
    # Run the query through the RAG chain
    # The chain takes a string question and returns a string answer
    answer = rag_chain.invoke(question)
    
    print(f"Answer: {answer}\n")
    
    # Retrieve source documents separately for display
    # source_docs = retriever.invoke(question)
    
    # # Display source documents used for the answer
    # print("Source chunks used:")
    # for i, doc in enumerate(source_docs, 1):
    #     print(f"\nChunk {i}:")
    #     print(doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content)
    
    return answer

# ============================================================================
# MAIN EXECUTION
# ============================================================================
def main():
    """
    Main function to demonstrate the RAG pipeline.
    """
    # Path to your local file
    # Update this path to point to your actual text file
    file_path = "sample_document.txt"
    
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found!")
        print("\nCreating a sample file for demonstration...")
    
    # Execute the RAG pipeline
    try:
        # Step 1: Load the document
        documents = load_document(file_path)
        
        # Step 2: Split into chunks
        chunks = split_documents(documents)
        
        # Step 3: Create vector store
        vector_store = create_vector_store(chunks)
        
        # Step 4: Create RAG chain
        rag_chain, retriever = create_rag_chain(vector_store)
        
        # Step 5: Ask questions
        print("\n" + "=" * 80)
        print("RAG SYSTEM READY - You can now ask questions!")
        print("=" * 80)
        
        
        
        
        
        # Interactive mode (optional)
        print("\nInteractive Mode - Type 'quit' to exit")
        while True:
            user_question = input("\nYour question: ").strip()
            if user_question.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            if user_question:
                ask_question(rag_chain, retriever, user_question)
    
    except Exception as e:
        print(f"Error: {str(e)}")
        print("\nMake sure you have:")
        print("1. Set your OPENAI_API_KEY environment variable")
        print("2. Installed required packages: pip install langchain openai faiss-cpu tiktoken")

if __name__ == "__main__":
    main()
