import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface SearchResult {
  answer: string;
  sources: Array<{
    file: string;
    relevance: number;
  }>;
  context_used: number;
  status: string;
}

export interface Document {
  content: string;
  metadata: Record<string, any>;
  relevance_score: number;
}

export interface StatusResponse {
  status: string;
  document_chunks: number;
  embedding_model: string;
  mcp_servers: string[];
}

export const searchAPI = {
  search: (query: string, topK: number = 5, useMCP: boolean = false): Promise<SearchResult> =>
    api.post('/api/search', { query, top_k: topK, use_mcp: useMCP }).then(res => res.data),

  searchDocuments: (query: string, topK: number = 5): Promise<{ documents: Document[] }> =>
    api.get('/api/search/documents', { params: { query, top_k: topK } }).then(res => res.data),

  getStatus: (): Promise<StatusResponse> =>
    api.get('/api/status').then(res => res.data),

  getMCPServers: (): Promise<{ connected_servers: string[] }> =>
    api.get('/api/mcp/servers').then(res => res.data),

  connectMCPServer: (serverName: string, serverType: string) =>
    api.post('/api/mcp/connect', {}, { params: { server_name: serverName, server_type: serverType } }).then(res => res.data),

  healthCheck: () =>
    api.get('/health').then(res => res.data),
};

export default api;
