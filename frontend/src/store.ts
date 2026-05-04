import create from 'zustand';

interface SearchResult {
  answer: string;
  sources: Array<{ file: string; relevance: number }>;
  context_used: number;
}

interface Store {
  query: string;
  setQuery: (query: string) => void;
  results: SearchResult | null;
  setResults: (results: SearchResult | null) => void;
  loading: boolean;
  setLoading: (loading: boolean) => void;
  error: string | null;
  setError: (error: string | null) => void;
  useMCP: boolean;
  setUseMCP: (use: boolean) => void;
}

export const useStore = create<Store>((set) => ({
  query: '',
  setQuery: (query) => set({ query }),
  results: null,
  setResults: (results) => set({ results }),
  loading: false,
  setLoading: (loading) => set({ loading }),
  error: null,
  setError: (error) => set({ error }),
  useMCP: false,
  setUseMCP: (useMCP) => set({ useMCP }),
}));
