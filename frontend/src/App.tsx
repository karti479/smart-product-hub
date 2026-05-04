import React, { useState, useEffect } from 'react';
import { SearchBox } from './components/SearchBox';
import { ResultsDisplay } from './components/ResultsDisplay';
import { Features } from './components/Features';
import { useStore } from './store';
import { searchAPI } from './api/client';
import { Brain } from 'lucide-react';

function App() {
  const { results, loading, error } = useStore();
  const [apiHealth, setApiHealth] = useState(false);

  useEffect(() => {
    // Check API health on mount
    searchAPI.healthCheck()
      .then(() => setApiHealth(true))
      .catch(() => setApiHealth(false));
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 to-white">
      {/* Header */}
      <header className="border-b border-gray-200 bg-white shadow-sm sticky top-0 z-50">
        <div className="max-w-6xl mx-auto px-4 py-6 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Brain className="text-blue-600" size={28} />
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Smart Product Hub</h1>
              <p className="text-sm text-gray-600">AI-Powered Knowledge Retrieval</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <div className={`h-3 w-3 rounded-full ${apiHealth ? 'bg-green-500' : 'bg-red-500'}`} />
            <span className="text-xs text-gray-600">{apiHealth ? 'API Online' : 'API Offline'}</span>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-6xl mx-auto px-4 py-12">
        {/* Hero */}
        <section className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            Find Product Insights Instantly
          </h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto mb-8">
            Search your entire knowledge base with AI-powered questions. Get instant answers backed by
            real sources from your product data.
          </p>
        </section>

        {/* Search Box */}
        <SearchBox onSearch={() => window.scrollTo({ top: 800, behavior: 'smooth' })} />

        {/* Results */}
        <ResultsDisplay loading={loading} results={results} error={error} />

        {/* Features */}
        {!results && <Features />}
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-200 bg-gray-50 mt-16">
        <div className="max-w-6xl mx-auto px-4 py-8 text-center text-gray-600">
          <p>
            Smart Product Hub • Built with RAG & MCP • Powered by Claude AI
          </p>
          <p className="text-sm mt-2">
            <a href="https://github.com" className="text-blue-600 hover:underline">
              View on GitHub
            </a>
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
