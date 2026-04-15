# Quick Start Guide

## 1️⃣  Setup (One Time)

```bash
# Navigate to project
cd langchain-rag-test

# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## 2️⃣  Run Tests (Single Command)

```bash
pytest tests/test_rag.py -v
```

## 3️⃣  What Happens

```
✓ Browser launches (non-headless, so you can see it)
✓ Navigates to https://opensource-demo.orangehrmlive.com/
✓ Fills username: "Admin"
✓ Fills password: "admin123"
✓ Clicks login button
✓ Waits for page load
✓ Clicks PIM tab
✓ Verifies page loaded with "Employee" text
✓ Browser closes
```

**Expected Output:**
```
tests/test_rag.py::TestRAG::test_login_and_navigate PASSED [100%]
✓ Page loaded
✓ Username entered
✓ Password entered
✓ Logged in
✓ Navigated to PIM
✓ Test passed - PIM page loaded

======================== 1 passed in 25.30s ========================
```

## 📝 Test File Breakdown

**Location:** `tests/test_rag.py`

```python
class TestRAG:
    def test_login_and_navigate(self, page, rag_manager):
        # Step 1: Navigate
        page.goto("https://...")
        
        # Step 2: Fill username
        rag_manager.perform_action("Enter username", "fill", "Admin")
        
        # Step 3: Fill password
        rag_manager.perform_action("Enter password", "fill", "admin123")
        
        # Step 4: Click login
        rag_manager.perform_action("Click login button", "click")
        
        # Step 5: Click PIM
        rag_manager.perform_action("Click PIM tab", "click")
        
        # Step 6: Verify
        assert "Employee" in page.content()
```

## 🔄 How RAG Works (Behind the Scenes)

When you call:
```python
rag_manager.perform_action("Click PIM tab", "click")
```

It does:
1. **RAG Retrieval** → Searches knowledge base for "PIM" info
2. **DOM Parsing** → Extracts all clickable elements from HTML
3. **Smart Matching** → Finds the best element for "PIM tab"
4. **Execute** → Uses Playwright to click it
5. **Verify** → Confirms action succeeded

## 📂 Key Files

| File | Purpose |
|------|---------|
| `tests/test_rag.py` | Main test file |
| `tests/conftest.py` | Fixtures & setup |
| `framework/core/rag_locator_manager.py` | RAG orchestration |
| `framework/dom/dom_chunker.py` | HTML parsing |
| `framework/rag/knowledge_base.py` | Vector DB |
| `documents/*.txt` | Knowledge base content |
| `FLOW.md` | Detailed flow diagram |

## ⚙️  Configuration

Edit `tests/conftest.py` to change:

```python
class TestConfig:
    BASE_URL = "https://opensource-demo.orangehrmlive.com/"
    HEADLESS = False  # Set to True for headless mode
    KB_PATH = "./chroma_db"
    DOCS_PATH = "./documents"
```

## 🐛 Troubleshooting

**Error: "ModuleNotFoundError"**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**Error: "Playwright browser not found"**
```bash
# Install browsers
playwright install chromium
```

**Test takes too long or hangs**
```bash
# Set headless mode (faster)
# In tests/conftest.py: HEADLESS = True
```

**Can't find element**
- Check knowledge base has relevant documents
- Verify page fully loads before action
- Check browser console for JavaScript errors

## 📚 See Also

- `README_SIMPLIFIED.md` - Full framework overview
- `FLOW.md` - Detailed test execution flow
- `IMPLEMENTATION_SUMMARY.md` - Architecture details

## ✨ Features

✅ RAG-powered automation  
✅ Smart element detection  
✅ Comprehensive logging  
✅ Memory tracking  
✅ Intelligent retry logic  
✅ Pytest integration  

## 🎯 Next Steps

1. Run the test: `pytest tests/test_rag.py -v`
2. Check the FLOW.md to understand what's happening
3. Modify test to automate your own flows
4. Add more documents to `documents/` for better RAG
