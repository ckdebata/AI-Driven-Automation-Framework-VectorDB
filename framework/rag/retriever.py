from typing import List, Dict
from .knowledge_base import KnowledgeBase

class Retriever:
    """Retrieves relevant documents based on queries."""
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
    
    def retrieve(self, query: str, n_results: int = 5) -> List[str]:
        """
        Retrieve relevant documents for a query.
        
        Args:
            query: Search query
            n_results: Number of results
            
        Returns:
            List of relevant document contents
        """
        results = self.kb.search(query, n_results)
        return [doc['content'] for doc in results]
    
    def retrieve_with_context(self, query: str, n_results: int = 5) -> Dict:
        """
        Retrieve documents with full metadata and context.
        
        Args:
            query: Search query
            n_results: Number of results
            
        Returns:
            Dictionary with documents and metadata
        """
        results = self.kb.search(query, n_results)
        return {
            'query': query,
            'documents': results,
            'count': len(results)
        }
    
    def retrieve_for_locator(self, step: str) -> List[str]:
        """
        Retrieve relevant documents for element location.
        
        Args:
            step: Step description (e.g., "Click Admin tab")
            
        Returns:
            List of relevant page structure documents as plain text strings
        """
        # Simply retrieve and return text content
        query = f"Find element for: {step}"
        results = self.kb.search(query, n_results=3)
        return [doc.get('content', '') if isinstance(doc, dict) else str(doc) for doc in results]
