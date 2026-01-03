/**
 * ============================================================================
 * 📁 Sidebar Component - Navigation
 * ============================================================================
 */

import React from 'react';
import { motion } from 'framer-motion';
import { 
  MessageSquare, 
  Settings, 
  History, 
  Database,
  Zap,
  Shield
} from 'lucide-react';

const Sidebar = ({ currentView, setCurrentView }) => {
  const menuItems = [
    { id: 'chat', icon: MessageSquare, label: 'Chat', color: 'cyber-primary' },
    { id: 'history', icon: History, label: 'History', color: 'neon-purple' },
    { id: 'workflows', icon: Zap, label: 'Workflows', color: 'neon-orange' },
    { id: 'data', icon: Database, label: 'Data', color: 'neon-blue' },
    { id: 'security', icon: Shield, label: 'Security', color: 'neon-green' },
    { id: 'settings', icon: Settings, label: 'Settings', color: 'gray-400' },
  ];

  return (
    <aside className="w-20 glass border-r border-cyber-primary/30 flex flex-col items-center py-6 space-y-4">
      {menuItems.map((item, index) => {
        const Icon = item.icon;
        const isActive = currentView === item.id;
        
        return (
          <motion.button
            key={item.id}
            onClick={() => setCurrentView(item.id)}
            className={`
              w-14 h-14 rounded-xl flex flex-col items-center justify-center
              transition-all duration-200 group relative
              ${isActive 
                ? 'bg-gradient-to-br from-cyber-primary/20 to-neon-purple/20 border border-cyber-primary' 
                : 'hover:bg-white/5 border border-transparent'
              }
            `}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.05 }}
          >
            <Icon className={`w-6 h-6 ${isActive ? `text-${item.color}` : 'text-gray-400 group-hover:text-white'}`} />
            
            {/* Tooltip */}
            <div className="absolute left-full ml-4 px-3 py-2 bg-black/90 text-white text-sm rounded-lg opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none z-50 border border-cyber-primary/50">
              {item.label}
            </div>

            {/* Active indicator */}
            {isActive && (
              <motion.div
                className="absolute -right-1 top-1/2 -translate-y-1/2 w-1 h-8 bg-cyber-primary rounded-full"
                layoutId="activeIndicator"
              />
            )}
          </motion.button>
        );
      })}

      {/* Spacer */}
      <div className="flex-1" />

      {/* Version info */}
      <div className="text-xs text-gray-600 font-mono">
        v0.1.0
      </div>
    </aside>
  );
};

export default Sidebar;
