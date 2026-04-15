"""Pytest configuration and fixtures."""

import pytest
import logging
from pathlib import Path
from playwright.sync_api import sync_playwright, Browser, Page
from framework.rag.knowledge_base import KnowledgeBase
from framework.rag.document_processor import DocumentProcessor
from framework.core.rag_locator_manager import RAGLocatorManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TestConfig:
    """Test configuration."""
    BASE_URL = "https://opensource-demo.orangehrmlive.com/"
    HEADLESS = False
    KB_PATH = "./chroma_db"
    DOCS_PATH = "./documents"


@pytest.fixture(scope="session")
def knowledge_base():
    """Initialize knowledge base with documents."""
    kb = KnowledgeBase(db_path=TestConfig.KB_PATH, collection_name="automation_docs")
    processor = DocumentProcessor()
    documents = processor.load_text_files(TestConfig.DOCS_PATH)
    if documents:
        kb.add_documents(documents)
        logger.info(f"Loaded {len(documents)} documents")
    return kb


@pytest.fixture(scope="function")
def browser():
    """Create browser instance."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=TestConfig.HEADLESS)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser: Browser) -> Page:
    """Create page instance."""
    page = browser.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def rag_manager(page: Page, knowledge_base: KnowledgeBase) -> RAGLocatorManager:
    """Initialize RAG manager."""
    return RAGLocatorManager(page, knowledge_base=knowledge_base, use_llm=False)


def pytest_configure(config):
    """Configure pytest markers."""
    config.addinivalue_line("markers", "smoke: Smoke tests")
    config.addinivalue_line("markers", "navigation: Navigation tests")

