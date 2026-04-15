from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from typing import Optional

class IntentRecognizer:
    """Recognizes user intent using LLM."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        self.llm = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=0.3
        )
        
        self.intent_prompt = ChatPromptTemplate.from_template(
            """You are an automation intent analyzer. Given a user action or step description, 
            determine what the user is trying to accomplish on a web page.
            
            Step/Action: {step}
            
            Provide a clear, concise intent (one sentence). Focus on what element needs to be interacted with and why.
            Intent:"""
        )
    
    def recognize(self, step: str) -> str:
        """
        Recognize the intent behind a user action.
        
        Args:
            step: Action step description
            
        Returns:
            Intent description
        """
        chain = self.intent_prompt | self.llm | StrOutputParser()
        intent = chain.invoke({"step": step})
        return intent.strip()
    
    def categorize_action(self, step: str) -> dict:
        """
        Categorize the type of action (login, navigation, form, etc).
        
        Args:
            step: Action step description
            
        Returns:
            Dictionary with action category and confidence
        """
        categorize_prompt = ChatPromptTemplate.from_template(
            """Categorize this automation step into one of: LOGIN, NAVIGATION, FORM_FILL, CLICK, SEARCH, VERIFY, OTHER
            
            Step: {step}
            
            Respond with: CATEGORY
            Category:"""
        )
        
        chain = categorize_prompt | self.llm | StrOutputParser()
        category = chain.invoke({"step": step})
        return {"category": category.strip(), "step": step}
