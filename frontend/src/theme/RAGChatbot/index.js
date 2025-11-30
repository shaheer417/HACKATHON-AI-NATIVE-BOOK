import React, { useState, useEffect, useRef } from 'react';
import styles from './styles.module.css';
import { v4 as uuidv4 } from 'uuid';

const API_BASE_URL = process.env.NODE_ENV === 'production' ? '/api' : 'http://localhost:8000/api';

const RAGChatbot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState(null);
  const [showExamples, setShowExamples] = useState(true);
  const messagesEndRef = useRef(null);

  // Sample Questions
  const sampleQuestions = [
    "What is Physical AI?",
    "How do humanoid robots maintain balance?",
    "What are the key challenges in robotics?"
  ];

  useEffect(() => {
    if (!sessionId) {
      setSessionId(uuidv4());
    }
  }, [sessionId]);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Initial Welcome Message
  useEffect(() => {
    if (isOpen && messages.length === 0) {
      setMessages([{
        sender: 'bot',
        text: "👋 Hi! I'm your AI assistant for Physical AI & Robotics. Ask me anything about the book!"
      }]);
    }
  }, [isOpen]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  const handleSendMessage = async (queryText = input, contextText = null) => {
    if (!queryText.trim()) return;

    // Hide examples once interaction starts
    setShowExamples(false);

    const userMessage = { sender: 'user', text: queryText };
    setMessages((prevMessages) => [...prevMessages, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const chatHistory = messages
        .filter(msg => msg.sender !== 'system') // Filter out system messages if any
        .map(msg => ({ 
          role: msg.sender === 'user' ? 'user' : 'assistant', 
          content: msg.text 
        }));

      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: queryText, // Changed from query to message
          session_id: sessionId,
          context_text: contextText,
          chat_history: chatHistory,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      setMessages((prevMessages) => [...prevMessages, { sender: 'bot', text: data.response, sources: data.sources }]); // Changed from data.answer to data.response
    } catch (error) {
      console.error("Error sending message:", error);
      setMessages((prevMessages) => [
        ...prevMessages,
        { sender: 'bot', text: "⚠️ Sorry, I'm having trouble connecting to the brain. Please ensure the backend is running." },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  // "Ask about this" feature logic
  useEffect(() => {
    const handleMouseUp = () => {
      const selection = window.getSelection();
      const selectedText = selection.toString().trim();
      if (selectedText.length > 0) {
        // Automatically open chat and send selected text as context
        // Note: In a real UX, you might want a button first to confirm intent
        setIsOpen(true);
        handleSendMessage(`Tell me more about: "${selectedText}"`, selectedText);
      }
    };

    document.addEventListener('mouseup', handleMouseUp);
    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, []);

  return (
    <>
      <button 
        className={styles.fab} 
        onClick={() => setIsOpen(!isOpen)}
        aria-label="Toggle Chat"
      >
        {isOpen ? '✕' : '💬'}
      </button>

      {isOpen && (
        <div className={styles.chatWindow}>
          <div className={styles.chatHeader}>
            <div className={styles.headerTitle}>
              <span>🤖</span> AI Assistant
            </div>
            <button className={styles.closeButton} onClick={() => setIsOpen(false)}>
              ✕
            </button>
          </div>

          <div className={styles.messagesContainer}>
            {messages.map((msg, index) => (
              <div key={index} className={`${styles.message} ${msg.sender === 'user' ? styles.userMessage : styles.assistantMessage}`}>
                <div>{msg.text}</div>
                {msg.sources && msg.sources.length > 0 && (
                  <div className={styles.sources}>
                    <strong>📚 Sources:</strong> {msg.sources.map(s => s.header).join(', ')}
                  </div>
                )}
              </div>
            ))}

            {isLoading && (
              <div className={styles.loadingIndicator}>
                <span className={styles.loadingDot}></span>
                <span className={styles.loadingDot}></span>
                <span className={styles.loadingDot}></span>
              </div>
            )}

            {showExamples && !isLoading && (
              <div className={styles.examplesContainer}>
                <p className={styles.examplesTitle}>💡 Try asking:</p>
                {sampleQuestions.map((q, idx) => (
                  <button 
                    key={idx} 
                    className={styles.exampleButton}
                    onClick={() => handleSendMessage(q)}
                  >
                    {q}
                  </button>
                ))}
              </div>
            )}
            
            <div ref={messagesEndRef} />
          </div>

          <div className={styles.inputContainer}>
            <textarea
              className={styles.input}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask about Physical AI..."
              rows={1}
              disabled={isLoading}
            />
            <button 
              className={styles.sendButton} 
              onClick={() => handleSendMessage()} 
              disabled={isLoading || !input.trim()}
            >
              ➤
            </button>
          </div>
        </div>
      )}
    </>
  );
};

export default RAGChatbot;
