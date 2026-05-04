import React from 'react';
import ReactMarkdown from 'react-markdown';
import { AlertCircle, FileText, TrendingUp } from 'lucide-react';

interface ResultsDisplayProps {
  loading: boolean;
  results: any;
  error: string | null;
}

export const ResultsDisplay: React.FC<ResultsDisplayProps> = ({ loading, results, error }) => {
  if (error) {
    return (
      <div className="mt-8 p-6 bg-red-50 border border-red-200 rounded-lg flex gap-4">
        <AlertCircle className="text-red-600 flex-shrink-0" size={24} />
        <div>
          <h3 className="font-semibold text-red-900">Error</h3>
          <p className="text-red-700">{error}</p>
        </div>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="mt-8 flex justify-center items-center py-12">
        <div className="flex flex-col items-center gap-4">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
          <p className="text-gray-600">Searching your knowledge base...</p>
        </div>
      </div>
    );
  }

  if (!results) {
    return null;
  }

  return (
    <div className="mt-8 space-y-6">
      {/* Answer Section */}
      <div className="bg-white border border-gray-200 rounded-lg p-6 shadow-md">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Answer</h2>
        <div className="prose prose-sm max-w-none">
          <ReactMarkdown>{results.answer}</ReactMarkdown>
        </div>
      </div>

      {/* Sources Section */}
      {results.sources && results.sources.length > 0 && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
          <div className="flex items-center gap-2 mb-4">
            <FileText size={20} className="text-blue-600" />
            <h3 className="text-lg font-semibold text-blue-900">Sources</h3>
          </div>
          <div className="space-y-3">
            {results.sources.map((source: any, idx: number) => (
              <div key={idx} className="flex items-center justify-between bg-white p-3 rounded border border-blue-100">
                <span className="text-sm text-gray-700">{source.file}</span>
                <div className="flex items-center gap-2">
                  <TrendingUp size={16} className="text-blue-600" />
                  <span className="text-xs font-semibold text-blue-600">
                    {(source.relevance * 100).toFixed(0)}%
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Context Info */}
      <div className="text-sm text-gray-600 p-4 bg-gray-50 rounded-lg">
        Answer generated using {results.context_used} relevant document(s) from your knowledge base.
      </div>
    </div>
  );
};
