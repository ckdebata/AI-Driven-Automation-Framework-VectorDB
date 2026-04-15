import os
from typing import List, Dict
import chromadb

class KnowledgeBase:
    """Vector database for storing and retrieving documents."""
    
    def __init__(self, db_path: str = "./chroma_db", collection_name: str = "automation_docs"):
        self.db_path = db_path
        self.collection_name = collection_name
        
        # Create directory if it doesn't exist
        os.makedirs(db_path, exist_ok=True)
        
        # Initialize Chroma client with new API
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_documents(self, documents: List[Dict[str, str]]) -> None:
        """
        Add documents to the knowledge base.
        
        Args:
            documents: List of dicts with 'id', 'content', 'metadata'
        """
        ids = []
        contents = []
        metadatas = []
        
        for doc in documents:
            ids.append(doc.get('id', f'doc_{len(ids)}'))
            contents.append(doc['content'])
            metadatas.append(doc.get('metadata', {}))
        
        self.collection.add(
            ids=ids,
            documents=contents,
            metadatas=metadatas
        )
        print(f"Added {len(documents)} documents to knowledge base")
    
    def search(self, query: str, n_results: int = 5) -> List[Dict]:
        """
        Search for relevant documents.
        
        Args:
            query: Search query
            n_results: Number of results to return
            
        Returns:
            List of relevant documents
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        documents = []
        if results['documents']:
            for i, doc in enumerate(results['documents'][0]):
                documents.append({
                    'content': doc,
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i] if 'distances' in results else 0
                })
        
        return documents
    
    def clear(self) -> None:
        """Clear all documents from the collection."""
        self.client.delete_collection(name=self.collection_name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )
