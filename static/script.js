// Tab Management
function showTab(tabName) {
    // Hide all tabs
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => tab.classList.remove('active'));
    
    // Remove active class from all buttons
    const buttons = document.querySelectorAll('.tab-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    
    // Show selected tab
    document.getElementById(tabName).classList.add('active');
    
    // Add active class to clicked button
    event.target.classList.add('active');
}

// Utility function for API calls
async function apiCall(endpoint, data) {
    const response = await fetch(endpoint, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error || 'API call failed');
    }
    
    return response.json();
}

// Show loading state
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    element.innerHTML = '';
    element.classList.add('loading');
}

// Hide loading state
function hideLoading(elementId) {
    const element = document.getElementById(elementId);
    element.classList.remove('loading');
}

// ============================================================================
// RAG Feature
// ============================================================================
async function queryRAG() {
    const query = document.getElementById('rag-query').value;
    
    if (!query.trim()) {
        alert('Please enter a query');
        return;
    }
    
    showLoading('rag-result');
    document.getElementById('rag-sources').innerHTML = '';
    
    try {
        const result = await apiCall('/api/rag/query', { query });
        
        hideLoading('rag-result');
        document.getElementById('rag-result').innerHTML = `<strong>Answer:</strong><br>${result.response}`;
        
        // Display sources
        if (result.sources && result.sources.length > 0) {
            let sourcesHtml = '<h3>📄 Sources:</h3>';
            result.sources.forEach((source, idx) => {
                sourcesHtml += `
                    <div class="source-item">
                        <strong>Source ${idx + 1}:</strong><br>
                        ${source.content}...
                    </div>
                `;
            });
            document.getElementById('rag-sources').innerHTML = sourcesHtml;
        }
    } catch (error) {
        hideLoading('rag-result');
        document.getElementById('rag-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

// ============================================================================
// Conversation Feature
// ============================================================================
let sessionId = 'session_' + Date.now();

async function sendMessage() {
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addMessage(message, 'user');
    input.value = '';
    
    // Add loading indicator
    const chatMessages = document.getElementById('chat-messages');
    const loadingDiv = document.createElement('div');
    loadingDiv.id = 'loading-indicator';
    loadingDiv.className = 'message assistant';
    loadingDiv.innerHTML = '<div class="message-label">Assistant</div>⏳ Thinking...';
    chatMessages.appendChild(loadingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    try {
        const result = await apiCall('/api/conversation/chat', { 
            message, 
            session_id: sessionId 
        });
        
        // Remove loading indicator
        loadingDiv.remove();
        
        // Add assistant response
        addMessage(result.response, 'assistant');
    } catch (error) {
        loadingDiv.remove();
        addMessage(`Error: ${error.message}`, 'assistant');
    }
}

function addMessage(text, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const label = sender === 'user' ? 'You' : 'Assistant';
    messageDiv.innerHTML = `
        <div class="message-label">${label}</div>
        ${text}
    `;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function clearConversation() {
    try {
        await apiCall('/api/conversation/clear', { session_id: sessionId });
        document.getElementById('chat-messages').innerHTML = '';
        sessionId = 'session_' + Date.now();
    } catch (error) {
        alert('Error clearing conversation: ' + error.message);
    }
}

// ============================================================================
// Chain Features
// ============================================================================
async function translateText() {
    const text = document.getElementById('translate-text').value;
    const language = document.getElementById('translate-lang').value;
    
    if (!text.trim()) {
        alert('Please enter text to translate');
        return;
    }
    
    showLoading('translate-result');
    
    try {
        const result = await apiCall('/api/chain/translate', { text, language });
        hideLoading('translate-result');
        document.getElementById('translate-result').innerHTML = `<strong>${language} Translation:</strong><br>${result.translation}`;
    } catch (error) {
        hideLoading('translate-result');
        document.getElementById('translate-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

async function summarizeText() {
    const text = document.getElementById('summarize-text').value;
    
    if (!text.trim()) {
        alert('Please enter text to summarize');
        return;
    }
    
    showLoading('summarize-result');
    
    try {
        const result = await apiCall('/api/chain/summarize', { text });
        hideLoading('summarize-result');
        document.getElementById('summarize-result').innerHTML = `<strong>Summary:</strong><br>${result.summary}`;
    } catch (error) {
        hideLoading('summarize-result');
        document.getElementById('summarize-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

async function analyzeSentiment() {
    const text = document.getElementById('sentiment-text').value;
    
    if (!text.trim()) {
        alert('Please enter text to analyze');
        return;
    }
    
    showLoading('sentiment-result');
    
    try {
        const result = await apiCall('/api/chain/sentiment', { text });
        hideLoading('sentiment-result');
        
        let sentimentClass = 'sentiment-neutral';
        if (result.sentiment) {
            if (result.sentiment.toLowerCase() === 'positive') sentimentClass = 'sentiment-positive';
            if (result.sentiment.toLowerCase() === 'negative') sentimentClass = 'sentiment-negative';
            
            document.getElementById('sentiment-result').innerHTML = `
                <strong>Sentiment:</strong> <span class="${sentimentClass}">${result.sentiment.toUpperCase()}</span><br>
                <strong>Confidence:</strong> ${(result.confidence * 100).toFixed(1)}%<br>
                <strong>Explanation:</strong> ${result.explanation}
            `;
        } else {
            document.getElementById('sentiment-result').innerHTML = result.result;
        }
    } catch (error) {
        hideLoading('sentiment-result');
        document.getElementById('sentiment-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

// ============================================================================
// Agent Feature
// ============================================================================
async function queryAgent() {
    const query = document.getElementById('agent-query').value;
    
    if (!query.trim()) {
        alert('Please enter a query');
        return;
    }
    
    showLoading('agent-result');
    
    try {
        const result = await apiCall('/api/agent/search', { query });
        hideLoading('agent-result');
        document.getElementById('agent-result').innerHTML = `<strong>Agent Response:</strong><br>${result.response}`;
    } catch (error) {
        hideLoading('agent-result');
        document.getElementById('agent-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

// ============================================================================
// Creative Feature
// ============================================================================
async function generateStory() {
    const topic = document.getElementById('story-topic').value;
    const genre = document.getElementById('story-genre').value;
    
    if (!topic.trim()) {
        alert('Please enter a story topic');
        return;
    }
    
    showLoading('story-outline');
    showLoading('story-result');
    
    try {
        const result = await apiCall('/api/creative/story', { topic, genre });
        
        hideLoading('story-outline');
        document.getElementById('story-outline').innerHTML = `<strong>📋 Story Outline:</strong><br>${result.outline}`;
        
        hideLoading('story-result');
        document.getElementById('story-result').innerHTML = `<strong>📖 Full Story:</strong><br>${result.story}`;
    } catch (error) {
        hideLoading('story-outline');
        hideLoading('story-result');
        document.getElementById('story-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

// ============================================================================
// Upload Feature
// ============================================================================
async function uploadDocument() {
    const fileInput = document.getElementById('file-upload');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('Please select a file');
        return;
    }
    
    showLoading('upload-result');
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/api/document/upload', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Upload failed');
        }
        
        const result = await response.json();
        hideLoading('upload-result');
        document.getElementById('upload-result').innerHTML = `
            <strong style="color: var(--success);">✅ Document processed successfully!</strong><br>
            <strong>Filename:</strong> ${result.filename}<br>
            <strong>Chunks created:</strong> ${result.chunks}<br><br>
            You can now query this document below field!
        `;
        
        fileInput.value = '';
    } catch (error) {
        hideLoading('upload-result');
        document.getElementById('upload-result').innerHTML = `<span style="color: var(--danger);">Error: ${error.message}</span>`;
    }
}

// ============================================================================
// Health Check
// ============================================================================
async function checkHealth() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();
        
        if (data.status === 'healthy') {
            document.getElementById('status').innerHTML = '✅ Online | RAG: ' + (data.rag_initialized ? '✅' : '❌');
        } else {
            document.getElementById('status').innerHTML = '❌ Offline';
        }
    } catch (error) {
        document.getElementById('status').innerHTML = '❌ Connection Error';
    }
}

// Check health on load and every 30 seconds
checkHealth();
setInterval(checkHealth, 30000);
