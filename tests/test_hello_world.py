"""
Smoke test for basic functionality.
"""

import pytest
import logging

logger = logging.getLogger(__name__)


@pytest.mark.smoke
def test_hello_world():
    """Basic smoke test to verify pytest is working."""
    logger.info("Running hello world test")
    assert 1 == 1
    logger.info("✓ Hello world test passed")


@pytest.mark.smoke
def test_framework_imports():
    """Test that all framework modules can be imported."""
    logger.info("Testing framework imports")
    
    try:
        from framework.core.rag_locator_manager import RAGLocatorManager
        from framework.rag.knowledge_base import KnowledgeBase
        from framework.rag.document_processor import DocumentProcessor
        from framework.dom.dom_chunker import DOMChunker
        
        logger.info("✓ All framework modules imported successfully")
        assert True
    except ImportError as e:
        logger.error(f"Import error: {e}")
        pytest.fail(f"Failed to import framework module: {e}")


@pytest.mark.smoke
def test_pytest_marks():
    """Test that pytest marks are working."""
    logger.info("Testing pytest marks")
    assert True
    logger.info("✓ Pytest marks test passed")
