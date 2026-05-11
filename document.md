Phase 1: Environment & Branching
Start Session: Open a new Claude session.

Rename Session: database setup.

Sync Local Repo: 
git pull origin main
Branch Creation:    

git checkout -b feature/database-setup

Phase 2: Specification & Planning

Draft Spec: Manually create the technical requirements.

Review: Ensure the spec aligns with the project goals.

Save Document: Store it as .claude/specs/01-database-setup.md.

Plan Mode: Initialize a plan by referencing the spec and existing logic:

Ref: .claude/specs/01-database-setup.md and ./database/db.py

Phase 3: Implementation & Validation
Execute Plan: Apply changes to the code.

Manual Review: Audit the AI's edits for logic or syntax errors.

Validation: Cross-check the working code against your .md spec document.

Iterate: Refine code if validation fails or edge cases appear.

Phase 4: Version Control & Cleanup
Stage Changes:

git add .
    ```
*   **Commit:**
    ```bash
    git commit -m "feat: initial database setup and spec"
    ```
*   **Push to Remote:** (Corrected "satabase" typo)
    ```bash
    git push origin feature/database-setup
    ```
*   **PR Management:** Create and merge the Pull Request on GitHub/GitLab.
*   **Main Sync:**
    
```bash
    git checkout main
    git pull origin main
    ```
*   **Branch Cleanup:**
    ```bash
    git branch -d feature/database-setup
    ```
    *(Note: Using `-d` is safer than `-D`; it prevents you from deleting the branch if it hasn't been fully merged yet.)*

---

### **Quick Tips for This Workflow**
1.  **Strict Pathing:** You mentioned saving to `.claude/specs/` but then referenced reading from `.claude/spec/`. I recommend sticking to the plural **`specs`** for the folder name to avoid "file not found" errors during Plan mode.
2.  **Linting:** Before you commit, it might be worth adding a **"Run Tests/Linting"** step right after implementation to catch any PEP8 or connection issues with `db.py`.