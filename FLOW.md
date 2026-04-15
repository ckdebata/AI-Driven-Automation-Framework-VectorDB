# Test Execution Flow Diagram

## Visual Flow: What Happens When You Run `pytest tests/test_rag.py -v`

```
╔════════════════════════════════════════════════════════════════╗
║  PYTEST COMMAND: pytest tests/test_rag.py -v                  ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 1: Load conftest.py & Fixtures                          ║
║                                                                ║
║  ✓ pytest_configure() → Register markers                       ║
║  ✓ knowledge_base fixture                                      ║
║    └─ KnowledgeBase() with Chroma DB                          ║
║    └─ DocumentProcessor().load_text_files("documents/")       ║
║    └─ Add documents to vector DB                              ║
║  ✓ browser fixture                                             ║
║    └─ sync_playwright()                                        ║
║    └─ chromium.launch(headless=False)                         ║
║  ✓ page fixture                                                ║
║    └─ browser.new_page()                                       ║
║  ✓ rag_manager fixture                                         ║
║    └─ RAGLocatorManager(page, knowledge_base)                ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 2: Test Method Starts                                   ║
║  class TestRAG → test_login_and_navigate()                    ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 3: Navigate to Login Page                               ║
║                                                                ║
║  page.goto("https://opensource-demo.orangehrmlive.com/")     ║
║  page.wait_for_load_state("networkidle")                      ║
║                                                                ║
║  [Browser launches, fetches page from URL]                    ║
║  [HTML: ~50KB raw HTML with forms, buttons, scripts]         ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 4A: First Action - Fill Username                        ║
║  rag_manager.perform_action("Enter username", "fill", "Admin")║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
┌─────────────────────────────┴──────────────────────────────┐
│                                                             │
▼                                                             ▼
╔═════════════════════════════════════╗  ╔══════════════════════════════════╗
║ 4A1: RAG Retrieval                  ║  ║ 4A2: DOM Parsing                 ║
║                                      ║  ║                                  ║
║ retriever.retrieve_for_locator()    ║  ║ chunker = DOMChunker(html)       ║
║  └─ Query: "Find element for:       ║  ║  └─ BeautifulSoup.parse(html)   ║
║     Enter username"                 ║  ║  └─ Find all <input> tags       ║
║  └─ Search Chroma vector DB         ║  ║  └─ Find all <button> tags      ║
║  └─ Find similar docs               ║  ║  └─ Find all <a> tags           ║
║  └─ Return relevant knowledge       ║  ║  └─ Find all menu items         ║
║     (e.g., "Username Input: ...")   ║  ║                                  ║
║                                      ║  ║ Result: {                        ║
║                                      ║  ║   "inputs": [                    ║
║                                      ║  ║     {"name": "username", ...},   ║
║                                      ║  ║     {"name": "password", ...}    ║
║                                      ║  ║   ],                             ║
║                                      ║  ║   "buttons": [...]               ║
║                                      ║  ║ }                                ║
╚═════════════════════════════════════╝  ╚═══════╤═══════════════════════════╝
                                                  │
                                                  ▼
                                        ╔═══════════════════════════╗
                                        ║ 4A3: Smart Locator Match  ║
                                        ║                            ║
                                        ║ step: "Enter username"    ║
                                        ║ action: "fill"            ║
                                        ║                            ║
                                        ║ Loop through inputs:       ║
                                        ║  ✓ name='username'        ║
                                        ║  ✓ placeholder='Username' ║
                                        ║    → MATCH!               ║
                                        ║                            ║
                                        ║ Generate selector:         ║
                                        ║ input[name='username']    ║
                                        ╚═══════╤═════════════════╝
                                                │
                                                ▼
                                    ╔══════════════════════════════╗
                                    ║ 4A4: Execute Action          ║
                                    ║                              ║
                                    ║ page.fill(                   ║
                                    ║   "input[name='username']", ║
                                    ║   "Admin"                   ║
                                    ║ )                           ║
                                    ║                              ║
                                    ║ [Playwright simulates user] ║
                                    ║ [Focus on input]            ║
                                    ║ [Type "Admin"]              ║
                                    ║                              ║
                                    ║ ✓ SUCCESS                   ║
                                    ╚════════╤═════════════════════╝
                                             │
                                             ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 4B: Second Action - Fill Password                       ║
║  rag_manager.perform_action("Enter password", "fill", ...)    ║
║  [Same flow as 4A1-4A4]                                        ║
║  └─ Selector: input[name='password']                          ║
║  └─ Value: "admin123"                                         ║
║  ✓ SUCCESS                                                     ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 4C: Third Action - Click Login Button                   ║
║  rag_manager.perform_action("Click login button", "click")     ║
║                                                                ║
║  [RAG Retrieval] → "Login button selector"                    ║
║  [DOM Parsing]   → Extract <button> elements                  ║
║  [Smart Match]   → Find button with text "Login"             ║
║                  → Selector: button:has-text('Login')         ║
║  [Execute]       → page.click("button:has-text('Login')")    ║
║  ✓ SUCCESS - Page navigates to dashboard                      ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 5: Wait for Page Load                                   ║
║                                                                ║
║  page.wait_for_load_state("networkidle")                      ║
║  [New HTML loaded: Dashboard page]                            ║
║  [Console ready, all resources loaded]                        ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 6: Fourth Action - Click PIM Tab                        ║
║  rag_manager.perform_action("Click PIM tab", "click")          ║
║                                                                ║
║  [RAG Retrieval] → Search for "PIM" navigation info           ║
║  [DOM Parsing]   → Extract menu items from sidebar            ║
║                   └─ Find <a> with text "PIM"                ║
║  [Smart Match]   → Selector: a:has-text('PIM')               ║
║  [Execute]       → page.click("a:has-text('PIM')")           ║
║  ✓ SUCCESS - Page navigates to PIM module                     ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 7: Wait & Verify                                        ║
║                                                                ║
║  page.wait_for_load_state("networkidle")                      ║
║  assert "Employee" in page.content()                          ║
║  [Check if "Employee" text exists in new page]                ║
║  ✓ SUCCESS - Assertion passed!                                ║
╚═════════════════════════════╤═════════════════════════════════╝
                              │
                              ▼
╔════════════════════════════════════════════════════════════════╗
║  STEP 8: Test Cleanup                                         ║
║                                                                ║
║  page.close()                                                  ║
║  browser.close()                                              ║
║  teardown fixtures                                             ║
║                                                                ║
║  ════════════════════════════════════════                      ║
║  ✓ TEST PASSED                                                 ║
║  ════════════════════════════════════════                      ║
╚════════════════════════════════════════════════════════════════╝
```

## Data Transformation at Each Step

```
Step 1: HTML String
────────────────────
<html>
  <body>
    <form>
      <input name="username" placeholder="Username">
      <input name="password" type="password" placeholder="Password">
      <button>Login</button>
    </form>
  </body>
</html>

                    ↓ DOMChunker.parse()

Step 2: Structured Dict
────────────────────
{
  "inputs": [
    {"name": "username", "placeholder": "Username", "selector": "input[name='username']"},
    {"name": "password", "placeholder": "Password", "selector": "input[name='password']"}
  ],
  "buttons": [
    {"text": "Login", "selector": "button:has-text('Login')"}
  ],
  "menu_items": [...]
}

                    ↓ Smart Locator Match

Step 3: CSS Selector
────────────────────
For "Enter username":
  input[name='username']

For "Click login button":
  button:has-text('Login')

For "Click PIM tab":
  a:has-text('PIM')

                    ↓ Playwright.click()

Step 4: Action Executed
────────────────────
✓ Text filled in input
✓ Button clicked
✓ Page navigated
✓ Assertion verified
```

## Knowledge Base Integration Points

```
Test Step: "Click PIM tab"

            ↓

RAG Retriever.retrieve_for_locator()

            ↓

Chroma Vector DB Search

Query Vector: "Find element for: Click PIM tab"
  ↓
Search similar documents in knowledge base
  ↓
Return:
  - "PIM: Personnel Information Management module"
  - "Navigation: Use sidebar links"
  - "PIM tab: Links to the PIM module"

This context helps smart matcher understand
the element better and select correct locator
```

## Summary: 5 Key Stages

```
┌──────────┐
│  Stage 1 │ → SETUP: Load fixtures, initialize RAG, launch browser
└────┬─────┘
     │
┌────▼──────┐
│  Stage 2  │ → FETCH: Get HTML from URL via Playwright
└────┬─────┘
     │
┌────▼──────┐
│  Stage 3  │ → PARSE & MATCH: DOMChunker + Smart locator matching
└────┬─────┘
     │
┌────▼──────┐
│  Stage 4  │ → EXECUTE: Playwright interacts with element
└────┬─────┘
     │
┌────▼──────┐
│  Stage 5  │ → VERIFY & CLEANUP: Assert results, close browser
└──────────┘
```
