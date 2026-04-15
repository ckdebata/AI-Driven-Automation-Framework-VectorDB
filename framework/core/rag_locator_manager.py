from framework.dom.dom_chunker import DOMChunker
from framework.rag.knowledge_base import KnowledgeBase
from framework.rag.retriever import Retriever
from framework.llm.chains import AutomationChain
from framework.llm.intent_recognizer import IntentRecognizer
from framework.core.memory import AutomationMemory
import time
import logging
from typing import Optional, List, Dict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RAGLocatorManager:
    """Enhanced locator manager using RAG and LLM with improved element detection."""
    
    def __init__(
        self, 
        page, 
        knowledge_base: Optional[KnowledgeBase] = None,
        use_llm: bool = True,
        openai_api_key: Optional[str] = None,
        headless: bool = False
    ):
        """
        Initialize RAG Locator Manager.
        
        Args:
            page: Playwright page object
            knowledge_base: Optional knowledge base for RAG
            use_llm: Whether to use LLM for locator generation
            openai_api_key: OpenAI API key
            headless: Whether browser is in headless mode
        """
        self.page = page
        self.memory = AutomationMemory()
        self.headless = headless
        
        # RAG Components
        self.kb = knowledge_base or KnowledgeBase()
        self.retriever = Retriever(self.kb)
        
        # LLM Components
        self.use_llm = use_llm
        if use_llm:
            try:
                self.automation_chain = AutomationChain(api_key=openai_api_key)
                self.intent_recognizer = IntentRecognizer(api_key=openai_api_key)
                logger.info("LLM components initialized successfully")
            except Exception as e:
                logger.warning(f"LLM initialization failed: {e}. Falling back to RAG-only mode.")
                self.use_llm = False
    
    def perform_action(self, step: str, action: str, value: str = None, retries: int = 3) -> bool:
        """
        Execute an action with RAG and LLM assistance.
        
        Args:
            step: Step description
            action: Action type (fill, click, etc.)
            value: Value to fill (for fill action)
            retries: Number of retries
            
        Returns:
            True if action succeeded
        """
        logger.info(f"Performing action: {action} - {step}")
        
        try:
            # Get page content and recognize intent
            intent = step
            if self.use_llm:
                try:
                    intent = self.intent_recognizer.recognize(step)
                    self.memory.set_context('last_intent', intent)
                    logger.debug(f"Recognized intent: {intent}")
                except Exception as e:
                    logger.debug(f"Intent recognition failed: {e}, using raw step")
            
            # Get locator using RAG-enhanced method
            locator = self._get_locator_with_rag(step, action)
            logger.info(f"Generated locator: {locator}")
            
            # Execute action with retry logic
            for attempt in range(retries):
                try:
                    logger.debug(f"Action attempt {attempt + 1}/{retries}: {action} with locator '{locator}'")
                    
                    if action == "fill":
                        self.page.fill(locator, value)
                        logger.info(f"Successfully filled: {step}")
                    elif action == "click":
                        # Add wait before clicking for navigation elements
                        self.page.wait_for_selector(locator, timeout=5000)
                        self.page.click(locator)
                        logger.info(f"Successfully clicked: {step}")
                    else:
                        raise Exception(f"Unknown action: {action}")
                    
                    # Record successful interaction
                    self.memory.add_interaction(
                        step=step,
                        action=action,
                        result="success",
                        metadata={'locator': locator, 'intent': intent}
                    )
                    return True
                    
                except Exception as e:
                    logger.warning(f"Attempt {attempt + 1} failed: {str(e)}")
                    if attempt < retries - 1:
                        logger.debug(f"Retrying in 1 second...")
                        time.sleep(1)
                    else:
                        # Record failed interaction
                        self.memory.add_interaction(
                            step=step,
                            action=action,
                            result=f"failed: {str(e)}",
                            metadata={'locator': locator, 'intent': intent}
                        )
                        raise Exception(f"Action '{step}' failed after {retries} retries: {e}")
            
            return False
        
        except Exception as e:
            logger.error(f"Error in perform_action: {e}")
            raise
    
    def _get_locator_with_rag(self, step: str, action: str) -> str:
        """
        Get locator using RAG retrieval and LLM with improved matching.
        
        Args:
            step: Step description
            action: Action type
            
        Returns:
            CSS locator
        """
        # Use RAG retrieval for locator guidance
        knowledge = ""
        try:
            relevant_docs = self.retriever.retrieve_for_locator(step)
            if relevant_docs and len(relevant_docs) > 0:
                # Handle list of strings from retriever
                doc_list = relevant_docs if isinstance(relevant_docs, list) else [relevant_docs]
                knowledge = "\n".join([
                    (doc if isinstance(doc, str) else str(doc))[:100] 
                    for doc in doc_list if doc
                ])
                self.memory.set_context('retrieved_docs', knowledge)
                logger.debug(f"Retrieved {len(relevant_docs)} relevant documents")
        except Exception as e:
            logger.debug(f"RAG retrieval failed: {e}")
        
        # Use LLM to generate locator
        if self.use_llm:
            try:
                html = self.page.content()
                elements = self._extract_elements(html)
                
                locator_info = self.automation_chain.generate_locator(
                    step=step,
                    page_context=html[:500],
                    available_elements=elements[:20]
                )
                
                if locator_info.get('confidence', 0) > 0.5:
                    logger.debug(f"LLM generated locator with confidence {locator_info['confidence']}")
                    return locator_info['selector']
            except Exception as e:
                logger.debug(f"LLM locator generation failed: {e}")
        
        # Fallback to enhanced DOM-based selection with smart matching
        return self._smart_locator_match(step, action)
    
    def _smart_locator_match(self, step: str, action: str) -> str:
        """
        Smart element matching using enhanced DOM chunker.
        
        Args:
            step: Step description
            action: Action type
            
        Returns:
            CSS locator
        """
        try:
            html = self.page.content()
            chunker = DOMChunker(html)
            step_lower = step.lower()
            
            logger.debug(f"Performing smart locator match for: {step}")
            
            # If action is "fill", prioritize input fields
            if action == "fill":
                inputs = chunker.get_inputs()
                logger.debug(f"Found {len(inputs)} input fields")
                
                # Direct name matching
                for inp in inputs:
                    name = (inp.get('name') or '').lower()
                    placeholder = (inp.get('placeholder') or '').lower()
                    input_id = (inp.get('id') or '').lower()
                    
                    # Check for username
                    if any(kw in step_lower for kw in ['username', 'user email', 'email']):
                        if any(kw in name or kw in placeholder or kw in input_id 
                               for kw in ['username', 'user', 'email']):
                            logger.info(f"Matched username input: {inp.get('selector')}")
                            return inp.get('selector') or f"input[name='{name}']"
                    
                    # Check for password
                    if any(kw in step_lower for kw in ['password', 'pass']):
                        if any(kw in name or kw in placeholder or kw in input_id 
                               for kw in ['password', 'pass']):
                            logger.info(f"Matched password input: {inp.get('selector')}")
                            return inp.get('selector') or f"input[name='{name}']"
                    
                    # Check for direct match
                    if placeholder and placeholder in step_lower or step_lower in placeholder:
                        logger.info(f"Matched input by placeholder: {inp.get('selector')}")
                        return inp.get('selector') or f"input[placeholder='{placeholder}']"
                    
                    if name and name in step_lower or step_lower in name:
                        logger.info(f"Matched input by name: {inp.get('selector')}")
                        return inp.get('selector') or f"input[name='{name}']"
                
                # Fallback to first input
                if inputs:
                    logger.info(f"Falling back to first input field")
                    return inputs[0].get('selector') or f"input[name='{inputs[0].get('name')}']"
            
            # If action is "click", use smart button/link matching
            else:
                # First try menu items (most likely for navigation)
                menu_items = chunker.get_menu_items()
                logger.debug(f"Found {len(menu_items)} menu items")
                
                for item in menu_items:
                    item_text = (item.get('text') or '').lower()
                    if item_text and item_text in step_lower or step_lower in item_text:
                        logger.info(f"Matched menu item: {item.get('selector')}")
                        return item.get('selector')
                
                # Then try buttons and links
                buttons = chunker.get_buttons()
                logger.debug(f"Found {len(buttons)} buttons/links")
                
                for btn in buttons:
                    btn_text = (btn.get('text') or '').lower()
                    
                    # Priority keywords for different buttons
                    if any(kw in step_lower for kw in ['login', 'submit']):
                        if any(kw in btn_text for kw in ['login', 'submit', 'sign in']):
                            logger.info(f"Matched login button: {btn.get('selector')}")
                            return btn.get('selector')
                    
                    # Direct text matching
                    if btn_text and (btn_text in step_lower or step_lower in btn_text):
                        logger.info(f"Matched button by text: {btn.get('selector')}")
                        return btn.get('selector')
                
                # Try all clickables if nothing matched yet
                all_clickables = chunker.get_all_clickables()
                logger.debug(f"Found {len(all_clickables)} total clickable elements")
                
                for el in all_clickables:
                    el_text = (el.get('text') or '').lower()
                    if el_text and el_text in step_lower or step_lower in el_text:
                        logger.info(f"Matched clickable via fuzzy match: {el.get('selector')}")
                        return el.get('selector')
                
                # Ultimate fallback
                if buttons:
                    logger.warning(f"No perfect match found, using first button as fallback")
                    return buttons[0].get('selector')
            
            # Default fallbacks
            logger.warning(f"Could not find element for: {step}, using generic {action} fallback")
            return "input" if action == "fill" else "button"
        
        except Exception as e:
            logger.error(f"Smart locator match failed: {e}")
            return "input" if action == "fill" else "button"
    
    def _extract_elements(self, html: str) -> List[str]:
        """Extract element identifiers from HTML."""
        elements = []
        
        # Find buttons
        import re
        buttons = re.findall(r'<button[^>]*>([^<]*)</button>', html)
        for btn in buttons[:5]:
            elements.append(f"button: {btn}")
        
        # Find inputs
        inputs = re.findall(r'<input[^>]*placeholder="([^"]*)"', html)
        for inp in inputs[:5]:
            elements.append(f"input: {inp}")
        
        # Find links
        links = re.findall(r'<a[^>]*>([^<]*)</a>', html)
        for link in links[:5]:
            elements.append(f"link: {link}")
        
        return elements
    
    def get_memory(self) -> Dict:
        """Get automation memory summary."""
        return self.memory.get_summary()
