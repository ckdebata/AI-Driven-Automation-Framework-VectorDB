import os
from typing import List, Dict
from pathlib import Path

class DocumentProcessor:
    """Process and chunk documents for RAG system."""
    
    @staticmethod
    def load_text_files(directory: str, extension: str = ".txt") -> List[Dict]:
        """
        Load text documents from a directory.
        
        Args:
            directory: Path to documents directory
            extension: File extension to look for
            
        Returns:
            List of document dicts with id, content, metadata
        """
        documents = []
        
        if not os.path.exists(directory):
            return documents
        
        for file_path in Path(directory).glob(f"*{extension}"):
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            doc = {
                'id': file_path.stem,
                'content': content,
                'metadata': {
                    'source': str(file_path),
                    'filename': file_path.name,
                    'size': len(content)
                }
            }
            documents.append(doc)
        
        return documents
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap
        
        return chunks
    
    @staticmethod
    def create_chunked_documents(
        file_path: str, 
        chunk_size: int = 500, 
        overlap: int = 50
    ) -> List[Dict]:
        """
        Load a file and create chunked documents.
        
        Args:
            file_path: Path to file
            chunk_size: Chunk size
            overlap: Chunk overlap
            
        Returns:
            List of chunked document dicts
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        chunks = DocumentProcessor.chunk_text(content, chunk_size, overlap)
        
        file_name = os.path.basename(file_path)
        documents = []
        
        for i, chunk in enumerate(chunks):
            documents.append({
                'id': f"{Path(file_path).stem}_chunk_{i}",
                'content': chunk,
                'metadata': {
                    'source': file_path,
                    'filename': file_name,
                    'chunk_index': i,
                    'total_chunks': len(chunks)
                }
            })
        
        return documents
