import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Send, Briefcase, User, Bot, MapPin,
  Code, ChevronRight, Plus, MessageSquare, Trash2,
  Sparkles, Info
} from 'lucide-react';

const API_URL = 'http://localhost:5000';

const Sidebar = ({ onClearChat, onSelectHistory }) => {
  const historyItems = [
    "Resume Help - Python Dev",
    "Jobs in Pune 2024",
    "Interview Prep Alpha",
    "MERN Stack Openings"
  ];

  return (
    <aside className="sidebar border-r border-white/10">
      <div className="flex items-center gap-3 px-2 mb-6">
        <div className="w-8 h-8 bg-[#10a37f] rounded flex items-center justify-center">
          <Briefcase size={18} className="text-white" />
        </div>
        <h1 className="text-sm font-bold text-white tracking-tight leading-tight">
          CareerBot <br />
          <span className="text-[10px] text-slate-400 font-normal uppercase">AI Career Assistant</span>
        </h1>
      </div>

      <button
        onClick={() => window.location.reload()}
        className="new-chat-btn"
      >
        <Plus size={16} />
        New chat
      </button>

      <div className="history-section">
        {historyItems.map((item, idx) => (
          <div
            key={idx}
            className="history-item"
            onClick={() => onSelectHistory(item)}
          >
            <MessageSquare size={14} className="text-slate-400" />
            {item}
          </div>
        ))}
      </div>

      <div className="mt-auto pt-4 border-t border-white/10 flex flex-col gap-1">
        <button
          onClick={onClearChat}
          className="history-item hover:bg-red-500/10 text-slate-400 hover:text-red-400"
        >
          <Trash2 size={14} />
          Clear conversations
        </button>
      </div>
    </aside>
  );
};

const Message = ({ msg }) => {
  const isUser = msg.sender === 'user';

  return (
    <div className={`message-row ${isUser ? 'user' : 'bot'}`}>
      <div className="bubble">
        <p className="whitespace-pre-wrap">{msg.text}</p>

        {msg.data?.jobs && (
          <div className="mt-4 pt-4 border-t border-white/10 space-y-3">
            {msg.data.jobs.slice(0, 3).map((job, idx) => (
              <div key={idx} className="bg-white/5 p-3 rounded-lg border border-white/5 text-sm">
                <div className="font-bold text-[#10a37f] mb-1">{job.title}</div>
                <div className="text-xs text-slate-400">{job.company} • {job.location}</div>
              </div>
            ))}
            <button className="text-[10px] text-[#10a37f] font-bold uppercase tracking-wider flex items-center gap-1">
              View all matches <ChevronRight size={10} />
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

const TypingIndicator = () => (
  <div className="message-row bot">
    <div className="bubble">
      <div className="typing-dots">
        <div className="dot" />
        <div className="dot" />
        <div className="dot" />
      </div>
    </div>
  </div>
);

function App() {
  const [messages, setMessages] = useState([
    {
      sender: 'bot',
      text: 'Hi! I am your CareerBot Assistant. I can help you find jobs in Pune, Bangalore, or anywhere else. What are you looking for today?',
      timestamp: new Date().toISOString()
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const handleClearChat = () => {
    setMessages([{
      sender: 'bot',
      text: 'Chat cleared. How can I help you now?',
      timestamp: new Date().toISOString()
    }]);
  };

  const sendMessage = async (text) => {
    if (!text.trim() || isLoading) return;

    const userMsg = {
      sender: 'user',
      text: text,
      timestamp: new Date().toISOString()
    };

    setMessages(prev => [...prev, userMsg]);
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, { message: text });
      const botMsg = {
        sender: 'bot',
        text: response.data.message,
        data: response.data.data,
        timestamp: new Date().toISOString()
      };
      setMessages(prev => [...prev, botMsg]);
    } catch (error) {
      console.error('Chat error:', error);
      setMessages(prev => [...prev, {
        sender: 'bot',
        text: 'Sorry, I am having trouble connecting to the server. Please check if the backend is running.',
        timestamp: new Date().toISOString()
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSend = (e) => {
    e.preventDefault();
    sendMessage(input);
    setInput('');
  };

  const handleSelectHistory = (text) => {
    sendMessage(text);
  };

  return (
    <div className="app-layout">
      <Sidebar
        onClearChat={handleClearChat}
        onSelectHistory={handleSelectHistory}
      />

      <main className="main-content">
        <header className="top-bar">
          Career Search Chatbot
        </header>

        <div className="chat-messages">
          <AnimatePresence>
            {messages.map((msg, idx) => (
              <Message key={idx} msg={msg} />
            ))}
          </AnimatePresence>
          {isLoading && <TypingIndicator />}
          <div ref={chatEndRef} />
        </div>

        <div className="input-container" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
          <p style={{ width: '100%', textAlign: 'center', fontSize: '11px', color: '#64748b', marginBottom: '12px', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '4px' }}>
            <Info size={10} /> CareerBot can make mistakes. Check important info.
          </p>
          <div className="input-wrapper" style={{ width: '100%', maxWidth: '800px' }}>
            <form onSubmit={handleSend} className="flex-1">
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Search jobs, ask for resume help..."
                className="input-field"
                style={{ padding: '0 16px' }}
              />
            </form>
            <button
              onClick={handleSend}
              disabled={!input.trim() || isLoading}
              className="send-btn"
            >
              <Send size={18} />
            </button>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
