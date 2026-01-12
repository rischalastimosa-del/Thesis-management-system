# 🤝 Contributing Guide

Thank you for contributing to the **Thesis Management System** project. This document outlines the rules, workflow, and best practices to ensure smooth collaboration and high-quality code.

This project follows a **Pull Request–based GitHub workflow**. Direct pushes to the `main` branch are **not allowed**.

---

## 📌 General Rules

- ❌ Do **NOT** push directly to the `main` branch
- ✅ Always work on a **feature branch**
- ✅ One service or task per branchgit
- ❌ Do **NOT** commit secrets, credentials, or `.env` files
- ✅ Follow the project folder structure

---

## 🌿 Branch Strategy & GitHub Workflow (Step-by-Step)

This project follows a **Pull Request–based GitHub workflow** to keep the code stable and organized.

### 🔹 Branch Types

```
main        → stable / final code (DO NOT push directly)
develop     → integration branch (optional but recommended)
feature/*   → individual work
```

**Branch Rules:**
- ❌ Never push directly to `main`
- ✅ All changes must go through a Pull Request (PR)
- ✅ Each feature or service gets its own `feature/*` branch

---

## 🧭 GitHub Workflow Tutorial (For Everyone)

Follow these steps **every time you work on the project**.

### 👤 Step 1: Clone the Repository (One-time)

```bash
git clone <repository-url>
cd thesis-management-system
```

---

### 🌱 Step 2: Create a Feature Branch

Always create a new branch before coding:

```bash
git checkout -b feature/your-task-name
```

Examples:
- `feature/auth-jwt`
- `feature/document-sql`
- `feature/group-workflow`

---

### 💻 Step 3: Work on Your Assigned Task

- Only modify files related to your assigned service
- Do NOT touch other services unless instructed
- Keep commits small and focused

---

### 💾 Step 4: Commit Your Changes

```bash
git add .
git commit -m "Short but clear description of changes"
```

Good commit examples:
- `Add SQLite tables for document service`
- `Implement JWT validation middleware`

---

### 🚀 Step 5: Push Your Branch

```bash
git push origin feature/your-task-name
```

---

### 🔀 Step 6: Open a Pull Request (PR)

**PLEASE REFER TO PULL_REQUEST.md for a comprehensive guide**


---

## 👑 Leader Workflow (For Project Lead)

As the project leader, you are responsible for:

1. Reviewing all pull requests
2. Checking file placement and structure
3. Ensuring no secrets or database files are committed
4. Running the service locally if needed
5. Approving and merging the PR

Only the leader may:
- Merge PRs into `main`
- Resolve merge conflicts

---

## 🌿 Branch Naming Conven

Use the following format:

```
feature/<service-or-task-name>
```

Examples:
- `feature/auth-login`
- `feature/document-service-sql`
- `feature/reporting-export`

---

## 🔄 Contribution Workflow

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd thesis-management-system
```

---

### 2️⃣ Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

---

### 3️⃣ Make Your Changes

- Work **only on your assigned service**
- Place SQL files in the correct `database/` folder
- Keep code clean and readable

---

### 4️⃣ Commit Your Changes

Use clear and descriptive commit messages:

```bash
git add .
git commit -m "Add SQL tables for document service"
```

---

### 5️⃣ Push Your Branch

```bash
git push origin feature/your-feature-name
```

---

### 6️⃣ Open a Pull Request (PR)

On GitHub:
- **Base branch:** `main`
- **Compare branch:** your feature branch

**PR Title Example:**
```
Document Service – Initial Setup
```

**PR Description Example:**
```
- Added SQLite schema
- Added Flask routes
- No breaking changes
```

---

## 👀 Code Review Process

- All pull requests require **at least one approval**
- The project leader reviews and merges PRs
- You may be asked to revise your code before approval

Do **NOT** merge your own pull request.

---

## 🗂 File & Folder Guidelines

- Each service must stay within its own folder
- Shared utilities go in the `shared/` directory
- Frontend changes go in the `frontend/` folder

Example:
```
services/document-service/
├── app.py
├── database/
│   └── schema.sql
└── requirements.txt
```

---

## 🔐 Security Guidelines

Never commit:

- `.env` files
- API keys or secrets
- SQLite `.db` files
- OAuth credentials

Use environment variables instead.

---

## 🧪 Testing & Verification

Before opening a PR:

- Run the service locally
- Check for syntax errors
- Ensure the service starts without crashing

---

## 🏫 Academic Integrity

This project is for **academic purposes only**.

- Do not copy code without attribution
- Ensure all contributions are original or properly referenced

---

## 📞 Questions or Help

If you are unsure about anything:

- Ask in the group chat
- @ mention the project leader on GitHub

Happy coding 🚀
