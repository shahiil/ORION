/**
 * ============================================================================
 * 📊 Status Bar Component - Bottom status bar
 * ============================================================================
 */

import React from 'react';
import { motion } from 'framer-motion';
import { Activity, HardDrive, Cpu } from 'lucide-react';

const StatusBar = ({ isOnline, apiStatus }) => {
  return (
    <footer className="h-8 glass border-t border-cyber-primary/30 flex items-center justify-between px-6 text-xs font-mono">
      {/* Left side - System info */}
      <div className="flex items-center space-x-4 text-gray-500">
        <div className="flex items-center space-x-1">
          <Activity className="w-3 h-3" />
          <span>System Active</span>
        </div>
        
        <div className="flex items-center space-x-1">
          <Cpu className="w-3 h-3" />
          <span>Groq Engine</span>
        </div>

        <div className="flex items-center space-x-1">
          <HardDrive className="w-3 h-3" />
          <span>PouchDB Ready</span>
        </div>
      </div>

      {/* Right side - Connection status */}
      <div className="flex items-center space-x-2">
        <motion.div
          animate={{
            opacity: [0.5, 1, 0.5],
          }}
          transition={{
            duration: 2,
            repeat: Infinity,
          }}
          className={`w-2 h-2 rounded-full ${
            apiStatus === 'connected' ? 'bg-neon-green' : 'bg-red-500'
          }`}
        />
        <span className="text-gray-500">
          {isOnline ? 'Network Active' : 'Offline Mode'} • {apiStatus === 'connected' ? 'API Connected' : 'API Offline'}
        </span>
      </div>
    </footer>
  );
};

export default StatusBar;
