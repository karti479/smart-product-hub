import React, { useState } from 'react';
import { Search, Loader } from 'lucide-react';
import { searchAPI } from '../api/client';
import { useStore } from '../store';

export const SearchBox: React.FC<{ onSearch: () => void }> = ({ onSearch }) => {
  const { query, setQuery, setLoading, setError, useMCP, setUseMCP } = useStore();
  const [localLoading, setLocalLoading] = useState(false);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    try {
      setLocalLoading(true);
      setError(null);
      setLoading(true);

      const results = await searchAPI.search(query, 5, useMCP);
      useStore.setState({ results });
      onSearch();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Search failed');
    } finally {
      setLocalLoading(false);
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto">
      <form onSubmit={handleSearch} className="space-y-4">
        <div className="relative">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask anything about your product... (e.g., 'What's our pricing strategy?')"
            className="w-full px-6 py-4 text-lg border-2 border-blue-200 rounded-lg focus:outline-none focus:border-blue-500 shadow-lg"
          />
          <button
            type="submit"
            disabled={localLoading || !query.trim()}
            className="absolute right-3 top-1/2 -translate-y-1/2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white p-2 rounded-lg transition"
          >
            {localLoading ? <Loader className="animate-spin" size={20} /> : <Search size={20} />}
          </button>
        </div>

        <div className="flex items-center gap-4">
          <label className="flex items-center gap-2 cursor-pointer">
            <input
              type="checkbox"
              checked={useMCP}
              onChange={(e) => setUseMCP(e.target.checked)}
              className="w-4 h-4"
            />
            <span className="text-sm text-gray-700">Include MCP data sources</span>
          </label>
          <span className="text-xs text-gray-500">(Slack, Notion, Files)</span>
        </div>
      </form>
    </div>
  );
};
