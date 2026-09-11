# MovieFlow AI Refactoring & Architecture Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Refactor and restructure MovieFlow AI into a clean, modular, robust Python automation tool and upload it to GitHub.

**Architecture:** Decouple monolithic code into a layered architecture: `config.py` for global settings, `core/` for GuerrillaMail and Selenium automation services, `ui/` for CustomTkinter dashboard and theming, and `main.py` for application lifecycle and thread-pool execution.

**Tech Stack:** Python 3.10+, CustomTkinter, Selenium WebDriver, Requests, tksvg, Pillow, PyInstaller.

**Spec:** Refactor `D:\Tools\Movie Flow\` to fix statistic counter bug, modularize code, provide clean error handling, add `requirements.txt`, update `README.md`, and publish to GitHub (`Jarotttttt/MovieFlow`).

## Global Constraints

- Working directory: `D:\Tools\Movie Flow\`
- Python version target: 3.10+ (current system: 3.11.9)
- GUI Framework: CustomTkinter (dark theme, Neon Cyan accent `#06B6D4`)
- Automation: Selenium WebDriver with anti-detection flags
- Email Provider: GuerrillaMail JSON API
- Git repository: `Jarotttttt/MovieFlow` (public)

---

### Task 1: Project Cleanup & Environment Setup

**Files:**
- Create: `D:\Tools\Movie Flow\requirements.txt`
- Create: `D:\Tools\Movie Flow\.gitignore`
- Modify: Remove `build/`, `dist/`, and `__pycache__/`

- [ ] **Step 1: Clean build and cache artifacts**
- [ ] **Step 2: Create requirements.txt**
- [ ] **Step 3: Update .gitignore**

---

### Task 2: Core Configuration & Theme Extraction

**Files:**
- Create: `D:\Tools\Movie Flow\config.py`
- Create: `D:\Tools\Movie Flow\ui\theme.py`
- Create: `D:\Tools\Movie Flow\ui\__init__.py`

- [ ] **Step 1: Create config.py with app constants, timeouts, and credentials**
- [ ] **Step 2: Create ui/theme.py with color palette and font definitions**

---

### Task 3: Core Service Modules (Email & Account Creator)

**Files:**
- Create: `D:\Tools\Movie Flow\core\__init__.py`
- Create: `D:\Tools\Movie Flow\core\email_service.py`
- Create: `D:\Tools\Movie Flow\core\account_creator.py`

- [ ] **Step 1: Create core/email_service.py with GuerrillaMail API client & link extraction**
- [ ] **Step 2: Create core/account_creator.py with stealth Chrome driver, registration flow, and boolean return**

---

### Task 4: UI Refactoring

**Files:**
- Modify: `D:\Tools\Movie Flow\ui\app_ui.py`

- [ ] **Step 1: Refactor ui/app_ui.py to consume ui.theme, handle layout cleanly, and maintain backward compatibility**

---

### Task 5: Application Orchestrator & Entry Point

**Files:**
- Modify: `D:\Tools\Movie Flow\main.py`

- [ ] **Step 1: Refactor main.py to orchestrate ThreadPoolExecutor, update UI counters accurately with True/False returns, and manage driver lifecycle**

---

### Task 6: Documentation & PyInstaller Spec Update

**Files:**
- Modify: `D:\Tools\Movie Flow\MovieFlow.spec`
- Modify: `D:\Tools\Movie Flow\README.md`

- [ ] **Step 1: Update MovieFlow.spec with new module paths**
- [ ] **Step 2: Update README.md with complete architecture diagram and quickstart guide**

---

### Task 7: Verification & Testing

**Files:**
- Test: Syntax check and import validation on all modules

- [ ] **Step 1: Run syntax validation (`python -m py_compile`) on all python files**
- [ ] **Step 2: Run unit test / import test to verify all services initialize**

---

### Task 8: Git Commit & GitHub Publishing

**Files:**
- Commit all changes and push to `Jarotttttt/MovieFlow`

- [ ] **Step 1: Stage all files and commit with conventional commit message**
- [ ] **Step 2: Create public GitHub repo `Jarotttttt/MovieFlow` and push `main` branch**
