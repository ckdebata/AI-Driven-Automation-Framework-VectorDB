"""Streamlined RAG automation tests."""

import pytest
import logging

logger = logging.getLogger(__name__)


class TestRAG:
    """RAG automation test suite - Login and Navigation."""
    
    @pytest.mark.smoke
    def test_login_and_navigate(self, page, rag_manager):
        """Test login and navigation to PIM tab."""
        # Navigate to login page
        page.goto("https://opensource-demo.orangehrmlive.com/")
        page.wait_for_load_state("networkidle")
        logger.info("✓ Page loaded")
        
        # Login
        rag_manager.perform_action("Enter username", "fill", "Admin")
        logger.info("✓ Username entered")
        
        rag_manager.perform_action("Enter password", "fill", "admin123")
        logger.info("✓ Password entered")
        
        rag_manager.perform_action("Click login button", "click")
        page.wait_for_load_state("networkidle")
        logger.info("✓ Logged in")
        
        # Navigate to PIM
        rag_manager.perform_action("Click PIM tab", "click")
        page.wait_for_load_state("networkidle")
        logger.info("✓ Navigated to PIM")
        
        # Verify
        assert "Employee" in page.content()
        logger.info("✓ Test passed - PIM page loaded")


