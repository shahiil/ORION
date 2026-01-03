/**
 * ============================================================================
 * 🎨 Header Component - Cyberpunk Style
 * ============================================================================
 */

import React from 'react';
import { motion } from 'framer-motion';
import { Radio, Wifi, WifiOff } from 'lucide-react';

const Header = ({ isOnline, apiStatus }) => {
  const getStatusColor = () => {
    if (!isOnline) return 'text-red-500';
    if (apiStatus === 'connected') return 'text-neon-green';
    if (apiStatus === 'checking') return 'text-yellow-500';
    return 'text-red-500';
  };

  const getStatusText = () => {
    if (!isOnline) return 'OFFLINE';
    if (apiStatus === 'connected') return 'ONLINE';
    if (apiStatus === 'checking') return 'CONNECTING...';
    return 'DISCONNECTED';
  };

  return (
    <header className="h-16 glass border-b border-cyber-primary/30 flex items-center justify-between px-6 relative overflow-hidden">
      {/* Animated scan line */}
      <motion.div
        className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-cyber-primary to-transparent"
        animate={{
          x: ['-100%', '100%'],
        }}
        transition={{
          duration: 3,
          repeat: Infinity,
          ease: 'linear',
        }}
      />

      {/* Logo and title */}
      <div className="flex items-center space-x-4">
        <motion.div
          className="w-10 h-10 rounded-lg bg-gradient-to-br from-cyber-primary to-neon-purple flex items-center justify-center"
          whileHover={{ scale: 1.05, rotate: 180 }}
          transition={{ duration: 0.3 }}
        >
          <Radio className="w-6 h-6 text-white" />
        </motion.div>
        
        <div>
          <h1 className="text-xl font-bold text-cyber-primary text-glow font-mono">
            ORION
          </h1>
          <p className="text-xs text-gray-400 font-mono">
            Omnipresent Relay for Integrated Operations
          </p>
        </div>
      </div>

      {/* Status indicators */}
      <div className="flex items-center space-x-6">
        {/* Network status */}
        <div className="flex items-center space-x-2">
          {isOnline ? (
            <Wifi className="w-4 h-4 text-neon-green" />
          ) : (
            <WifiOff className="w-4 h-4 text-red-500" />
          )}
          <span className={`text-sm font-mono ${getStatusColor()}`}>
            {getStatusText()}
          </span>
        </div>

        {/* AI status indicator */}
        <motion.div
          className="flex items-center space-x-2"
          animate={{
            opacity: apiStatus === 'connected' ? [0.5, 1, 0.5] : 1,
          }}
          transition={{
            duration: 2,
            repeat: apiStatus === 'connected' ? Infinity : 0,
          }}
        >
          <div className={`w-2 h-2 rounded-full ${
            apiStatus === 'connected' ? 'bg-neon-green shadow-lg shadow-neon-green' :
            apiStatus === 'checking' ? 'bg-yellow-500' :
            'bg-red-500'
          }`} />
          <span className="text-sm font-mono text-gray-400">
            AI {apiStatus === 'connected' ? 'READY' : 'STANDBY'}
          </span>
        </motion.div>
      </div>
    </header>
  );
};

export default Header;
