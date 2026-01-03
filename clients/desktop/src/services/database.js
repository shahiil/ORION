/**
 * ============================================================================
 * 🗄️ Database Service - PouchDB Integration
 * ============================================================================
 * Handles offline-first data storage and sync with CouchDB server.
 * ============================================================================
 */

import PouchDB from 'pouchdb';

class DatabaseService {
  constructor() {
    // Local database (stored in browser/electron)
    this.localDB = new PouchDB('orion_local');
    
    // Remote database URL (your CouchDB server)
    this.remoteURL = 'http://localhost:5984/orion_chats';
    this.remoteDB = null;
    
    // Sync status
    this.syncHandler = null;
    this.isSyncing = false;
  }

  /**
   * Initialize sync with remote CouchDB
   */
  async startSync(username = 'admin', password = 'orion_secret_2024') {
    try {
      // Create remote DB connection with auth
      this.remoteDB = new PouchDB(this.remoteURL, {
        auth: {
          username,
          password,
        },
      });

      // Start bidirectional sync
      this.syncHandler = this.localDB.sync(this.remoteDB, {
        live: true,      // Keep syncing continuously
        retry: true,     // Retry if connection fails
      })
      .on('change', (info) => {
        console.log('📡 Sync change:', info);
        this.isSyncing = true;
      })
      .on('paused', (err) => {
        console.log('⏸️ Sync paused:', err);
        this.isSyncing = false;
      })
      .on('active', () => {
        console.log('🔄 Sync active');
        this.isSyncing = true;
      })
      .on('denied', (err) => {
        console.error('❌ Sync denied:', err);
      })
      .on('complete', (info) => {
        console.log('✅ Sync complete:', info);
        this.isSyncing = false;
      })
      .on('error', (err) => {
        console.error('⚠️ Sync error:', err);
        this.isSyncing = false;
      });

      console.log('✅ Database sync initialized');
      return true;
    } catch (error) {
      console.error('❌ Failed to start sync:', error);
      return false;
    }
  }

  /**
   * Stop sync
   */
  stopSync() {
    if (this.syncHandler) {
      this.syncHandler.cancel();
      this.syncHandler = null;
      console.log('🛑 Sync stopped');
    }
  }

  /**
   * Save a chat conversation
   */
  async saveConversation(messages) {
    try {
      const doc = {
        _id: `chat_${Date.now()}`,
        type: 'conversation',
        messages,
        timestamp: new Date().toISOString(),
      };

      const response = await this.localDB.put(doc);
      console.log('💾 Conversation saved:', response);
      return response;
    } catch (error) {
      console.error('❌ Error saving conversation:', error);
      throw error;
    }
  }

  /**
   * Get all conversations
   */
  async getConversations(limit = 50) {
    try {
      const result = await this.localDB.allDocs({
        include_docs: true,
        descending: true,
        limit,
      });

      return result.rows
        .filter(row => row.doc.type === 'conversation')
        .map(row => row.doc);
    } catch (error) {
      console.error('❌ Error getting conversations:', error);
      return [];
    }
  }

  /**
   * Delete a conversation
   */
  async deleteConversation(id) {
    try {
      const doc = await this.localDB.get(id);
      const response = await this.localDB.remove(doc);
      console.log('🗑️ Conversation deleted:', response);
      return response;
    } catch (error) {
      console.error('❌ Error deleting conversation:', error);
      throw error;
    }
  }

  /**
   * Get sync status
   */
  getSyncStatus() {
    return {
      isSyncing: this.isSyncing,
      hasRemote: !!this.remoteDB,
    };
  }

  /**
   * Manually trigger sync
   */
  async manualSync() {
    if (!this.remoteDB) {
      console.warn('⚠️ No remote database configured');
      return false;
    }

    try {
      await this.localDB.sync(this.remoteDB);
      console.log('✅ Manual sync complete');
      return true;
    } catch (error) {
      console.error('❌ Manual sync failed:', error);
      return false;
    }
  }
}

// Export singleton instance
export default new DatabaseService();
