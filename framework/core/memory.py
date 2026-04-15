from typing import List, Dict
from datetime import datetime

class AutomationMemory:
    """Memory system for storing conversation and automation context."""
    
    def __init__(self, max_memory: int = 50):
        self.max_memory = max_memory
        self.memory: List[Dict] = []
        self.context: Dict = {}
    
    def add_interaction(self, step: str, action: str, result: str, metadata: Dict = None) -> None:
        """
        Add an interaction to memory.
        
        Args:
            step: Step description
            action: Action performed
            result: Result of action
            metadata: Additional metadata
        """
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'step': step,
            'action': action,
            'result': result,
            'metadata': metadata or {}
        }
        
        self.memory.append(interaction)
        
        # Keep memory bounded
        if len(self.memory) > self.max_memory:
            self.memory = self.memory[-self.max_memory:]
    
    def get_recent_interactions(self, n: int = 10) -> List[Dict]:
        """Get recent interactions from memory."""
        return self.memory[-n:]
    
    def set_context(self, key: str, value: any) -> None:
        """Store context information."""
        self.context[key] = value
    
    def get_context(self, key: str, default=None) -> any:
        """Retrieve context information."""
        return self.context.get(key, default)
    
    def clear_memory(self) -> None:
        """Clear all memory."""
        self.memory = []
        self.context = {}
    
    def get_summary(self) -> Dict:
        """Get a summary of memory and context."""
        return {
            'total_interactions': len(self.memory),
            'recent': self.get_recent_interactions(5),
            'context': self.context
        }
