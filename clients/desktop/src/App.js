/**
 * ============================================================================
 * 🛰️ ORION Desktop - Main App Component
 * ============================================================================
 * The root component that manages the entire desktop application.
 * Features:
 * - Cyberpunk/Jarvis-inspired UI
 * - AI chat interface
 * - Offline-first with PouchDB
 * - Real-time sync with server
 * ============================================================================
 */

import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ChatInterface from './components/ChatInterface';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import './App.css';

function App() {
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [apiStatus, setApiStatus] = useState('checking');
  const [currentView, setCurrentView] = useState('chat'); // chat, settings, history, etc.

  // Monitor online/offline status
  useEffect(() => {
    const handleOnline = () => setIsOnline(true);
    const handleOffline = () => setIsOnline(false);

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

  // Check API health
  useEffect(() => {
    const checkAPIHealth = async () => {
      try {
        const response = await fetch('http://localhost:8000/health');
        if (response.ok) {
          setApiStatus('connected');
        } else {
          setApiStatus('error');
        }
      } catch (error) {
        setApiStatus('offline');
      }
    };

    checkAPIHealth();
    const interval = setInterval(checkAPIHealth, 30000); // Check every 30s

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="flex flex-col h-screen bg-cyber-dark overflow-hidden">
      {/* Animated grid background */}
      <div className="fixed inset-0 grid-background opacity-20 pointer-events-none" />
      
      {/* Header */}
      <Header isOnline={isOnline} apiStatus={apiStatus} />
      
      {/* Main content area */}
      <div className="flex flex-1 overflow-hidden relative">
        {/* Sidebar */}
        <Sidebar currentView={currentView} setCurrentView={setCurrentView} />
        
        {/* Main view */}
        <main className="flex-1 flex flex-col relative overflow-hidden">
          <AnimatePresence mode="wait">
            {currentView === 'chat' && (
              <motion.div
                key="chat"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="flex-1 flex flex-col"
              >
                <ChatInterface isOnline={isOnline} apiStatus={apiStatus} />
              </motion.div>
            )}
            
            {currentView === 'settings' && (
              <motion.div
                key="settings"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="flex-1 p-8"
              >
                <h2 className="text-2xl font-bold text-cyber-primary mb-4">
                  System Configuration
                </h2>
                <p className="text-gray-400">Settings panel coming soon...</p>
              </motion.div>
            )}
          </AnimatePresence>
        </main>
      </div>
      
      {/* Status bar */}
      <StatusBar isOnline={isOnline} apiStatus={apiStatus} />
    </div>
  );
}

export default App;
