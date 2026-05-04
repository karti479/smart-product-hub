import React from 'react';
import { Database, Zap, GitBranch } from 'lucide-react';

export const FeatureCard: React.FC<{
  icon: React.ReactNode;
  title: string;
  description: string;
}> = ({ icon, title, description }) => (
  <div className="p-6 bg-white border border-gray-200 rounded-lg shadow-sm hover:shadow-md transition">
    <div className="flex items-center gap-3 mb-3">
      <div className="text-blue-600">{icon}</div>
      <h3 className="font-semibold text-gray-900">{title}</h3>
    </div>
    <p className="text-sm text-gray-600">{description}</p>
  </div>
);

export const Features: React.FC = () => {
  return (
    <div className="mt-16 py-12 bg-gray-50 rounded-lg">
      <h2 className="text-2xl font-bold text-center text-gray-900 mb-12">Powered by Advanced AI</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <FeatureCard
          icon={<Database size={24} />}
          title="RAG Architecture"
          description="Retrieval-Augmented Generation combines your knowledge base with Claude AI for accurate, sourced answers."
        />
        <FeatureCard
          icon={<GitBranch size={24} />}
          title="MCP Integration"
          description="Connect to Slack, Notion, Google Drive, and more. Real-time data from all your sources."
        />
        <FeatureCard
          icon={<Zap size={24} />}
          title="Instant Answers"
          description="Get AI-powered answers in seconds with full source attribution and relevance scores."
        />
      </div>
    </div>
  );
};
