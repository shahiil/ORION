/**
 * ============================================================================
 * 🛰️ ORION Desktop - Preload Script
 * ============================================================================
 * This script runs in the renderer process before the web page loads.
 * It safely exposes specific Node.js APIs to the renderer.
 * 
 * Security: Uses contextBridge to expose only what's needed.
 * ============================================================================
 */

const { contextBridge, ipcRenderer } = require('electron');

// Expose protected methods to the renderer process
contextBridge.exposeInMainWorld('electron', {
  // App info
  getVersion: () => ipcRenderer.invoke('app:getVersion'),
  
  // Window controls
  minimizeWindow: () => ipcRenderer.send('window:minimize'),
  maximizeWindow: () => ipcRenderer.send('window:maximize'),
  closeWindow: () => ipcRenderer.send('window:close'),
  
  // Platform info
  platform: process.platform
});

// Expose a flag to know we're in Electron
contextBridge.exposeInMainWorld('isElectron', true);
