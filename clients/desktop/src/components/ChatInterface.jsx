/**
 * ============================================================================
 * 💬 Chat Interface Component - Main AI Chat UI
 * ============================================================================
 */

import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Send, Loader2, AlertCircle } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

const ChatInterface = ({ isOnline, apiStatus }) => {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: 'ORION systems initialized. How can I assist you today?',
      timestamp: new Date(),
    },
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Auto-scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(scrollToBottom, [messages]);

  // Send message to API
  const sendMessage = async () => {
    if (!input.trim() || isLoading) return;

    const userMessage = {
      role: 'user',
      content: input,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/api/v1/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: input,
          conversation_history: messages.slice(-10), // Last 10 messages for context
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      const assistantMessage = {
        role: 'assistant',
        content: data.response,
        provider: data.provider,
        model: data.model,
        responseTime: data.response_time,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      
      const errorMessage = {
        role: 'system',
        content: `⚠️ Error: ${error.message}. ${
          !isOnline ? 'You are offline.' : 'Please check if the server is running.'
        }`,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="flex-1 flex flex-col h-full">
      {/* Messages area */}
      <div className="flex-1 overflow-y-auto px-6 py-4 space-y-4">
        <AnimatePresence>
          {messages.map((msg, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -10 }}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`
                  max-w-[70%] rounded-2xl px-4 py-3 relative
                  ${msg.role === 'user'
                    ? 'bg-gradient-to-br from-cyber-primary/20 to-neon-purple/20 border border-cyber-primary/50 text-white'
                    : msg.role === 'system'
                    ? 'bg-red-500/10 border border-red-500/50 text-red-400'
                    : 'glass border border-white/10 text-gray-100'
                  }
                `}
              >
                {/* Message content */}
                <div className="prose prose-invert prose-sm max-w-none">
                  {msg.role === 'assistant' ? (
                    <ReactMarkdown>{msg.content}</ReactMarkdown>
                  ) : (
                    <p className="whitespace-pre-wrap">{msg.content}</p>
                  )}
                </div>

                {/* Metadata */}
                <div className="flex items-center justify-between mt-2 text-xs text-gray-500 font-mono">
                  <span>{msg.timestamp.toLocaleTimeString()}</span>
                  {msg.provider && (
                    <span className="flex items-center space-x-1">
                      <span className={msg.provider === 'groq' ? 'text-neon-green' : 'text-yellow-500'}>
                        {msg.provider}
                      </span>
                      {msg.responseTime && <span>• {msg.responseTime}s</span>}
                    </span>
                  )}
                </div>

                {/* Corner accent */}
                {msg.role === 'assistant' && (
                  <div className="absolute top-0 left-0 w-2 h-2 border-t-2 border-l-2 border-neon-green rounded-tl" />
                )}
              </div>
            </motion.div>
          ))}
        </AnimatePresence>

        {/* Loading indicator */}
        {isLoading && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="flex justify-start"
          >
            <div className="glass border border-white/10 rounded-2xl px-4 py-3">
              <Loader2 className="w-5 h-5 text-cyber-primary animate-spin" />
            </div>
          </motion.div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input area */}
      <div className="p-6 border-t border-white/10 glass">
        {/* Status message */}
        {apiStatus !== 'connected' && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="mb-4 flex items-center space-x-2 text-yellow-500 text-sm"
          >
            <AlertCircle className="w-4 h-4" />
            <span>Server offline. Messages will be queued until connection is restored.</span>
          </motion.div>
        )}

        <div className="flex items-end space-x-3">
          {/* Input field */}
          <div className="flex-1 relative">
            <textarea
              ref={inputRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Enter your message... (Shift+Enter for new line)"
              rows={1}
              className="
                w-full px-4 py-3 pr-12
                bg-white/5 border border-cyber-primary/30
                rounded-xl resize-none
                text-white placeholder-gray-500
                focus:outline-none focus:border-cyber-primary
                transition-all duration-200
                font-mono text-sm
              "
              style={{ maxHeight: '150px' }}
            />
          </div>

          {/* Send button */}
          <motion.button
            onClick={sendMessage}
            disabled={!input.trim() || isLoading}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            className={`
              p-3 rounded-xl transition-all duration-200
              ${input.trim() && !isLoading
                ? 'bg-gradient-to-br from-cyber-primary to-neon-purple border border-cyber-primary text-white shadow-lg shadow-cyber-primary/50'
                : 'bg-gray-700/50 border border-gray-600 text-gray-500 cursor-not-allowed'
              }
            `}
          >
            {isLoading ? (
              <Loader2 className="w-5 h-5 animate-spin" />
            ) : (
              <Send className="w-5 h-5" />
            )}
          </motion.button>
        </div>

        {/* Hint text */}
        <p className="mt-2 text-xs text-gray-500 font-mono">
          Powered by {isOnline ? 'Groq (Cloud)' : 'Ollama (Local)'} • {apiStatus === 'connected' ? 'Connected' : 'Offline Mode'}
        </p>
      </div>
    </div>
  );
};

export default ChatInterface;
