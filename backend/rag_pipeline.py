"""
RAG Pipeline Implementation
Handles document ingestion, retrieval, and LLM-based answer generation
"""

import logging
from typing import List, Dict, Any
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_anthropic import ChatAnthropic
from langchain.schema import Document
from langchain.prompts import ChatPromptTemplate
from config import settings


logger = logging.getLogger(__name__)


class RAGPipeline:
    """Implements RAG pattern for intelligent document retrieval and answering"""
    
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"}
        )
        
        self.vector_store = Chroma(
            embedding_function=self.embeddings,
            persist_directory=settings.CHROMA_DB_PATH,
            collection_name="product_knowledge"
        )
        
        self.llm = ChatAnthropic(
            api_key=settings.ANTHROPIC_API_KEY,
            model_name=settings.MODEL_NAME,
            temperature=0.7,
            max_tokens=1024
        )
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", " ", ""]
        )
        
    def ingest_document(self, file_path: str, metadata: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Ingest a document into the knowledge base
        
        Args:
            file_path: Path to the document
            metadata: Additional metadata to attach
            
        Returns:
            Ingestion result with document info
        """
        try:
            path = Path(file_path)
            
            # Load document based on file type
            if path.suffix.lower() == ".pdf":
                loader = PyPDFLoader(file_path)
                docs = loader.load()
            elif path.suffix.lower() in [".txt", ".md"]:
                loader = TextLoader(file_path, encoding="utf-8")
                docs = loader.load()
            else:
                raise ValueError(f"Unsupported file type: {path.suffix}")
            
            # Split into chunks
            chunks = self.text_splitter.split_documents(docs)
            
            # Add metadata
            if metadata:
                for chunk in chunks:
                    chunk.metadata.update(metadata)
            
            # Add to vector store
            self.vector_store.add_documents(chunks)
            self.vector_store.persist()
            
            logger.info(f"Ingested {len(chunks)} chunks from {file_path}")
            
            return {
                "status": "success",
                "file": str(path.name),
                "chunks_created": len(chunks),
                "total_tokens": sum(len(chunk.page_content.split()) for chunk in chunks)
            }
            
        except Exception as e:
            logger.error(f"Error ingesting document: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def retrieve_context(self, query: str, top_k: int = None) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for a query
        
        Args:
            query: Search query
            top_k: Number of documents to retrieve
            
        Returns:
            List of relevant documents with scores
        """
        if top_k is None:
            top_k = settings.TOP_K_DOCUMENTS
        
        try:
            results = self.vector_store.similarity_search_with_relevance_scores(
                query,
                k=top_k
            )
            
            context_docs = []
            for doc, score in results:
                if score >= settings.SIMILARITY_THRESHOLD:
                    context_docs.append({
                        "content": doc.page_content,
                        "metadata": doc.metadata,
                        "relevance_score": float(score)
                    })
            
            return context_docs
            
        except Exception as e:
            logger.error(f"Error retrieving context: {str(e)}")
            return []
    
    def generate_answer(self, query: str, context_docs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate answer using LLM with retrieved context
        
        Args:
            query: User's question
            context_docs: Retrieved context documents
            
        Returns:
            Generated answer with sources
        """
        try:
            # Build context string
            context = "\n\n".join([
                f"Source {i+1}:\n{doc['content']}"
                for i, doc in enumerate(context_docs)
            ])
            
            # Create prompt
            prompt = ChatPromptTemplate.from_template("""You are an AI assistant helping Product Managers find relevant information.

Context from knowledge base:
{context}

Question: {question}

Please provide a helpful answer based on the context provided. If the context doesn't contain relevant information, say so clearly.
Include references to sources when applicable.""")
            
            # Generate answer
            chain = prompt | self.llm
            response = chain.invoke({
                "context": context or "No relevant documents found.",
                "question": query
            })
            
            # Extract source information
            sources = [
                {
                    "file": doc.get("metadata", {}).get("source", "Unknown"),
                    "relevance": doc.get("relevance_score", 0)
                }
                for doc in context_docs[:3]
            ]
            
            return {
                "answer": response.content,
                "sources": sources,
                "context_used": len(context_docs),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def search(self, query: str, top_k: int = None) -> Dict[str, Any]:
        """
        Complete search pipeline: retrieve context and generate answer
        
        Args:
            query: User's question
            top_k: Number of documents to retrieve
            
        Returns:
            Complete search result with answer and sources
        """
        context_docs = self.retrieve_context(query, top_k)
        result = self.generate_answer(query, context_docs)
        return result
    
    def get_knowledge_base_stats(self) -> Dict[str, Any]:
        """Get statistics about the knowledge base"""
        try:
            collection = self.vector_store._collection
            doc_count = collection.count() if hasattr(collection, 'count') else "unknown"
            
            return {
                "status": "success",
                "document_chunks": doc_count,
                "embedding_model": settings.EMBEDDING_MODEL,
                "vector_db_path": settings.CHROMA_DB_PATH
            }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }
