from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from typing import Optional, Dict, List
from pydantic import BaseModel, Field

class LocatorInfo(BaseModel):
    """Locator information from LLM."""
    selector: str = Field(description="CSS selector for the element")
    confidence: float = Field(description="Confidence score 0-1")
    reasoning: str = Field(description="Why this selector was chosen")

class AutomationChain:
    """LangChain chains for intelligent web automation."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        self.llm = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=0.2
        )
    
    def generate_locator(self, step: str, page_context: str, available_elements: List[str]) -> Dict:
        """
        Generate a CSS selector for an element based on context.
        
        Args:
            step: Action step description
            page_context: Current page context (HTML snippet)
            available_elements: List of available elements on page
            
        Returns:
            Dictionary with selector, confidence, and reasoning
        """
        prompt = ChatPromptTemplate.from_template(
            """You are a web automation expert. Given a step description and page context, generate the best CSS selector.
            
            Step: {step}
            
            Page Context:
            {page_context}
            
            Available Elements:
            {elements}
            
            Generate a CSS selector that would best match the target element. Consider:
            1. Element type (button, link, input, etc.)
            2. Attributes (id, name, class, placeholder, text)
            3. XPath equivalents in CSS
            
            Respond in JSON format:
            {{"selector": "css_selector", "confidence": 0.95, "reasoning": "why_this_selector"}}
            
            JSON Response:"""
        )
        
        elements_str = "\n".join([f"- {elem}" for elem in available_elements[:10]])
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({
            "step": step,
            "page_context": page_context[:1000],  # Limit context size
            "elements": elements_str
        })
        
        try:
            import json
            return json.loads(response)
        except:
            return {
                "selector": "unknown",
                "confidence": 0.0,
                "reasoning": "Failed to parse LLM response"
            }
    
    def generate_next_step(self, current_goal: str, completed_steps: List[str]) -> Dict:
        """
        Generate the next automation step based on current goal.
        
        Args:
            current_goal: Overall automation goal
            completed_steps: List of steps already completed
            
        Returns:
            Dictionary with next step, action, and reasoning
        """
        completed_str = "\n".join([f"{i+1}. {step}" for i, step in enumerate(completed_steps)])
        
        prompt = ChatPromptTemplate.from_template(
            """You are an intelligent web automation assistant. Given a goal and completed steps, 
            determine the best next action.
            
            Goal: {goal}
            
            Completed Steps:
            {completed}
            
            What should be the next step to achieve the goal? Respond in format:
            {{"next_step": "description", "action": "fill|click|wait|verify", "reasoning": "why"}}
            
            JSON Response:"""
        )
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({
            "goal": current_goal,
            "completed": completed_str or "None yet"
        })
        
        try:
            import json
            return json.loads(response)
        except:
            return {
                "next_step": "unknown",
                "action": "wait",
                "reasoning": "Unable to determine next step"
            }
    
    def validate_action(self, step: str, action: str, result: str) -> bool:
        """
        Validate if an action was successful.
        
        Args:
            step: Step description
            action: Action performed
            result: Result/error message
            
        Returns:
            True if action was successful
        """
        prompt = ChatPromptTemplate.from_template(
            """Given a step, action, and result, determine if the action was successful.
            
            Step: {step}
            Action: {action}
            Result: {result}
            
            Respond with: SUCCESS or FAILED or RETRY
            Determination:"""
        )
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({
            "step": step,
            "action": action,
            "result": result
        })
        
        return "SUCCESS" in response.upper()
