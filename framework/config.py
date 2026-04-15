import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration for RAG framework."""
    
    # OpenAI API
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    
    # Vector Database
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./chroma_db")
    DOCUMENTS_PATH = os.getenv("DOCUMENTS_PATH", "./documents")
    
    # Automation
    BROWSER_HEADLESS = os.getenv("BROWSER_HEADLESS", "false").lower() == "true"
    TIMEOUT_MS = int(os.getenv("TIMEOUT_MS", "30000"))
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    
    # RAG
    USE_LLM = os.getenv("USE_LLM", "false").lower() == "true"
    USE_RAG = os.getenv("USE_RAG", "true").lower() == "true"
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "50"))
    
    @classmethod
    def is_configured(cls) -> bool:
        """Check if framework is properly configured."""
        return bool(cls.OPENAI_API_KEY) if cls.USE_LLM else True
    
    @classmethod
    def get_summary(cls) -> dict:
        """Get configuration summary."""
        return {
            "openai_configured": bool(cls.OPENAI_API_KEY),
            "use_llm": cls.USE_LLM,
            "use_rag": cls.USE_RAG,
            "database_path": cls.CHROMA_DB_PATH,
            "documents_path": cls.DOCUMENTS_PATH
        }
