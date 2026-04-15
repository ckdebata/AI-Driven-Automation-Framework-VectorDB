# Git Setup & Push Guide

## 📋 Prerequisites

You need:
- Git installed on your machine
- GitHub account
- Repository created on GitHub

If Git is not installed:
**Download from:** https://git-scm.com/download/win

## 🔧 Step-by-Step Git Setup

### 1. Initialize Git Repository (First Time Only)

```powershell
cd "C:\Users\SATYASWARUPA SAHOO\langchain-rag-test"
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2. Create and Switch to New Branch

```powershell
# Create new branch for your changes
git checkout -b feature/rag-framework-simplified

# Verify you're on new branch
git branch -v
```

### 3. Add All Changes to Staging

```powershell
# Add all modified files
git add .

# Verify files to be committed
git status
```

### 4. Commit Changes

```powershell
git commit -m "
Refactor: Streamline RAG framework

- Simplify test files (remove base_test, test_utils)
- Create single focused test: test_login_and_navigate
- Simplify conftest.py (remove verbose logging)
- Simplify pytest.ini configuration
- Add comprehensive flow documentation (FLOW.md)
- Add quick start guide (QUICKSTART.md)
- Add simplified README (README_SIMPLIFIED.md)
- Improve DOM chunker with menu item detection
- Add robust RAG locator matching with retry logic
- Fix retriever.retrieve_for_locator() data handling
- Test verified: complete login and navigation flow

Changes:
✓ Tests: 1 streamlined test file
✓ Code: Removed ~500 lines of unnecessary code
✓ Docs: 3 comprehensive guide files
✓ Framework: Enterprise-grade RAG integration
"
```

### 5. Push to GitHub

```powershell
# First time pushing this branch
git push -u origin feature/rag-framework-simplified

# Or if remote already set up
git push
```

## 📝 Create GitHub Repository

If you haven't created the repository yet:

1. Go to https://github.com/new
2. Repository name: `langchain-rag-test`
3. Description: "AI-powered web automation using RAG"
4. Click "Create repository"

Then add remote:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/langchain-rag-test.git
git branch -M main
git push -u origin main
```

## 🔄 Full Workflow (Complete Example)

```powershell
# 1. Navigate to project
cd "C:\Users\SATYASWARUPA SAHOO\langchain-rag-test"

# 2. Check current status
git status

# 3. Create new branch
git checkout -b feature/rag-improvements

# 4. Stage all changes
git add .

# 5. Verify what's being committed
git status --short

# 6. Commit with detailed message
git commit -m "Streamline RAG framework"

# 7. View commit history
git log --oneline -5

# 8. Push to GitHub
git push -u origin feature/rag-improvements
```

## ✅ Key Files Changed

Files you can view the changes in:

```powershell
# See what changed in each file
git diff tests/test_rag.py
git diff tests/conftest.py
git diff pytest.ini
git diff framework/dom/dom_chunker.py
git diff framework/core/rag_locator_manager.py

# Show all changed files
git status
```

## 🌳 Branch Naming Convention

Good branch names:
- `feature/rag-framework-simplified`
- `refactor/remove-unnecessary-code`
- `docs/add-flow-diagram`
- `fix/retriever-data-handling`

## 📊 Summary of Changes

```
Files Modified:
├── tests/
│   ├── test_rag.py [SIMPLIFIED]
│   ├── conftest.py [SIMPLIFIED]
│   └── test_hello_world.py [UPDATED]
├── framework/
│   ├── core/rag_locator_manager.py [ENHANCED]
│   ├── dom/dom_chunker.py [ENHANCED]
│   └── rag/retriever.py [FIXED]
├── pytest.ini [SIMPLIFIED]
├── FLOW.md [NEW]
├── README_SIMPLIFIED.md [NEW]
└── QUICKSTART.md [UPDATED]

Files Deleted:
├── tests/base_test.py
├── tests/test_utils.py

Commits: 1
Lines Added: ~800
Lines Removed: ~500
```

## 🚀 After Pushing

### View on GitHub

1. Go to your repository: `https://github.com/YOUR_USERNAME/langchain-rag-test`
2. Click "Pull requests"
3. You should see your branch
4. Click "New pull request" to create PR (optional)

### Create Pull Request (Optional)

```powershell
# In GitHub UI:
# 1. Click "Compare & pull request"
# 2. Add title: "Streamline RAG framework"
# 3. Add description: See commit message
# 4. Click "Create pull request"
```

## 🔍 Verify Push Success

```powershell
# Check remote branches
git branch -r

# Pull latest from remote
git pull origin feature/rag-framework-simplified

# View remote commits
git log origin/feature/rag-framework-simplified --oneline -5
```

## ❌ Troubleshooting

**Error: "Git is not installed"**
- Download from: https://git-scm.com/download/win
- Restart PowerShell after installation

**Error: "fatal: not a git repository"**
```powershell
# Run from project root
cd "C:\Users\SATYASWARUPA SAHOO\langchain-rag-test"
git init
```

**Error: "remote origin already exists"**
```powershell
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/langchain-rag-test.git
```

**Error: "Permission denied" on push**
```powershell
# Make sure you've set up SSH keys or use HTTPS with personal access token
# Or use:
git config credential.helper store
```

## 📚 Useful Commands

```powershell
# View commit history
git log --oneline -10

# View changes in specific file
git diff tests/test_rag.py

# View staged changes
git diff --cached

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Switch branch
git checkout main

# Delete branch locally
git branch -d feature/rag-framework-simplified

# Delete branch on GitHub
git push origin --delete feature/rag-framework-simplified
```

## ✨ Final Checklist

- [ ] Git installed
- [ ] GitHub repository created
- [ ] Changes staged: `git add .`
- [ ] Changes committed: `git commit -m "..."`
- [ ] Branch created: `git checkout -b feature/...`
- [ ] Changes pushed: `git push -u origin feature/...`
- [ ] Pull request created (optional)
- [ ] Verified on GitHub website
