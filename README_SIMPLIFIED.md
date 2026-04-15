# RAG Web Automation Framework

**AI-powered web automation using Retrieval-Augmented Generation (RAG)**

## Quick Start

```bash
# Run test
pytest tests/test_rag.py -v
```

## Test Execution Flow

```
┌─────────────────────────────────────────────────────────────┐
│ 1. pytest loads test from test_rag.py                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 2. conftest.py initializes fixtures:                        │
│    - knowledge_base (loads documents)                       │
│    - browser (launches Playwright)                          │
│    - page (new page instance)                               │
│    - rag_manager (RAG system initialization)                │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 3. Test starts: test_login_and_navigate()                   │
│    page.goto("https://...") ──> Raw HTML fetched            │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 4. rag_manager.perform_action("Enter username", "fill", ...) │
│                                                              │
│    ├─> RAG Retriever.retrieve_for_locator(step)            │
│    │   └─> Vector DB search for relevant docs              │
│    │       └─> Returns matching documents                  │
│    │                                                        │
│    ├─> DOMChunker parses HTML                              │
│    │   └─> extract inputs, buttons, menu items             │
│    │       └─> page.content() ──> BeautifulSoup ──> Dict   │
│    │                                                        │
│    ├─> Smart Locator Matching                              │
│    │   └─> Match step description with page elements       │
│    │       └─> Generate CSS selector                       │
│    │           └─> Return: input[name='username']          │
│    │                                                        │
│    └─> Execute Action                                      │
│        └─> page.fill(locator, value)                       │
│            └─> User "Admin" filled ✓                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 5. Repeat for: Enter password, Click login button           │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 6. page.wait_for_load_state() ──> Page loads               │
│    page: https://...dashboard/                              │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 7. rag_manager.perform_action("Click PIM tab", "click")     │
│    └─> Same as step 4:                                      │
│        ├─> RAG retrieval                                    │
│        ├─> DOM parsing                                      │
│        ├─> Smart matching ──> a:has-text('PIM')            │
│        └─> page.click(locator) ──> PIM clicked ✓           │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 8. Verification                                             │
│    assert "Employee" in page.content() ──> ✓ PASSED        │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 9. Cleanup: browser.close() ──> Test ends                  │
└─────────────────────────────────────────────────────────────┘
```

## Key Components

### 1. **DOM Chunker** (`framework/dom/dom_chunker.py`)
- Parses page HTML into structured data
- Extracts: inputs, buttons, menu items
- Generates CSS selectors

### 2. **RAG System** (`framework/rag/`)
- `knowledge_base.py`: Vector DB (Chroma)
- `retriever.py`: Search for relevant documents
- `document_processor.py`: Load knowledge from files

### 3. **RAG Locator Manager** (`framework/core/rag_locator_manager.py`)
- Orchestrates RAG + DOM + Playwright
- Smart element matching
- Retry logic with logging

### 4. **Test Configuration** (`tests/conftest.py`)
- Fixtures: knowledge_base, browser, page, rag_manager
- Setup/teardown automation

## Project Structure

```
langchain-rag-test/
├── framework/
│   ├── core/
│   │   ├── rag_locator_manager.py
│   │   └── memory.py
│   ├── dom/
│   │   └── dom_chunker.py
│   ├── rag/
│   │   ├── knowledge_base.py
│   │   ├── retriever.py
│   │   └── document_processor.py
│   ├── llm/
│   │   └── chains.py
│   └── config.py
├── tests/
│   ├── conftest.py
│   ├── test_rag.py
│   └── test_hello_world.py
├── documents/
│   ├── orangehrm_guide.txt
│   └── automation_best_practices.txt
├── chroma_db/
├── pytest.ini
└── requirements.txt
```

## Usage

### Single Command to Run Tests

```bash
pytest tests/test_rag.py -v
```

### Run Specific Test

```bash
pytest tests/test_rag.py::TestRAG::test_login_and_navigate -v
```

### Run with Markers

```bash
pytest -m smoke -v
```

## How It Works

1. **Test starts** → Fixtures initialize
2. **Page loaded** → HTML fetched from browser
3. **Action requested** → e.g., "Click PIM tab"
4. **RAG retrieval** → Search knowledge base for related docs
5. **DOM parsing** → Convert HTML to structured data (BeautifulSoup)
6. **Smart matching** → Find best HTML element for action
7. **Execute** → Use Playwright to interact with element
8. **Verify** → Check page state after action

## Key Features

- ✅ RAG-powered element detection
- ✅ Smart retry logic
- ✅ Comprehensive logging
- ✅ Memory tracking
- ✅ Knowledge base integration
- ✅ Pytest best practices

## Requirements

```
playwright>=1.40.0
langchain>=0.1.0
chromadb>=0.4.0
beautifulsoup4>=4.12.0
```

## Installation

```bash
pip install -r requirements.txt
playwright install chromium
```

## Environment Setup

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

## Running Tests

```bash
# Simple run
pytest tests/test_rag.py -v

# With logging
pytest tests/test_rag.py -v -s

# Specific test
pytest tests/test_rag.py::TestRAG::test_login_and_navigate -v
```

## Test Output

```
tests/test_rag.py::TestRAG::test_login_and_navigate PASSED [100%]
✓ Page loaded
✓ Username entered
✓ Password entered
✓ Logged in
✓ Navigated to PIM
✓ Test passed - PIM page loaded
```

## Troubleshooting

**Test fails to click element**
- Check DOM chunker is parsing all elements
- Verify RAG retriever is finding relevant docs

**Connection timeout**
- Ensure https://opensource-demo.orangehrmlive.com/ is accessible
- Check network connection

**Element not found**
- Browser might be headless (set `HEADLESS = False` in conftest.py)
- Verify page fully loaded before action
