# CLAUDE.md

## Project Overview

Spendly is a lightweight personal expense tracker built with Flask and SQLite. Students build this step-by-step to learn full-stack web development.

## Where Things Belong

spendly/
├── app.py # All Flask routes (entry point)
├── database/
│ └── db.py # SQLite layer (get_db, init_db, seed_db)
├── templates/ # Jinja2 templates
│ ├── base.html # Shared layout with navbar/footer
│ ├── index.html # Landing page
│ ├── register.html # Registration form
│ ├── login.html # Login form
│ ├── profile.html # User profile page
│ ├── dashboard.html # Dashboard with expense list
│ └── add_expense.html # Add/edit expense form
├── static/
│ ├── css/
│ │ └── style.css # Single stylesheet (fintech-style)
│ └── js/
│ └── main.js # Vanilla JS interactivity
├── tests/ # Pytest test files
│ ├── test_auth.py
│ ├── test_expenses.py
│ └── test_db.py
├── requirements.txt # Dependencies
├── .gitignore # Git ignore file
└── expenses.db # SQLite database (project root - DO NOT COMMIT)



## Code Style
- PEP 8 compliant
- 4 spaces indentation (no tabs)
- `snake_case` for functions and variables
- `PascalCase` for classes
- `UPPER_SNAKE_CASE` for constants
- Max line length: 88 characters (Black-compatible)
- Docstrings for all functions using triple double-quotes

### Tech Constraints 
Flask Routes
```python
@app.route('/path', methods=['GET', 'POST'])
def function_name():
    """Docstring explaining what this route does."""
    # Logic here
    return render_template('template.html', data=data)
SQLite Only 
Vanila js 
No New PIP packages -as is unless explicity told 
- Python 3.10+ assumed and 'match' statements are fine




## Commands

```bash
# Install dependencies (use venv Python)
venv\Scripts\pip.exe install -r requirements.txt

# Run the development server (port 5001)
venv\Scripts\python.exe app.pyersa

# Run all tests
venv\Scripts\pytest.exe

# Run a single test file
venv\Scripts\pytest.exe tests/test_auth.py

# Run a specific test
venv\Scripts\pytest.exe tests/test_auth.py::test_login_success
```

## Implemented vs Stub Routes


Route	Method	Status	Step	Description
/	GET	🔴 Stub	-	Landing page
/register	GET	🔴 Stub	2	Show registration form
/register	POST	🔴 Stub	2	Process registration
/login	GET	🔴 Stub	3	Show login form
/login	POST	🔴 Stub	3	Process login, set session
/logout	GET	🔴 Stub	3	Clear session, redirect
/profile	GET	🔴 Stub	4	Show user profile
/profile	POST	🔴 Stub	4	Update user profile
/dashboard	GET	🔴 Stub	5-6	Dashboard with expenses
/expenses/add	GET	🔴 Stub	7	Show add expense form
/expenses/add	POST	🔴 Stub	7	Process new expense
/expenses/<id>/edit	GET	🔴 Stub	8	Show edit form
/expenses/<id>/edit	POST	🔴 Stub	8	Update expense
/expenses/<id>/delete	POST	🔴 Stub	9	Delete expense
 
** DO not implement a stub route unless the acytive task explicity taregt that step .**


## Warnings and Things to Avoid

Issue	Why Avoid	Correct Approach

Forgetting row_factory	Returns tuples instead of dicts	conn.row_factory = sqlite3.Row in get_db()

Not enabling foreign keys	Cascade deletes won't work	conn.execute("PRAGMA foreign_keys = ON")

Storing passwords in plain text	Security disaster	Use werkzeug.security.generate_password_hash()
Hardcoding database path	Breaks on different systems	Use app.config['DATABASE'] = os.path.join(app.root_path, 'expenses.db')

Using request.form for JSON	Returns None for JSON requests	Use request.get_json() for API endpoints

Not closing database connections	Resource leaks	Use with get_db() as conn: pattern



🚫 Critical Security Violations - NEVER DO THESE

# ❌ SQL INJECTION - NEVER DO THIS
cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")

# ✅ ALWAYS use parameterized queries
cursor.execute("SELECT * FROM users WHERE email = ?", (email,))

# ❌ PLAIN TEXT PASSWORDS - NEVER DO THIS
if user_password == stored_password:

# ✅ ALWAYS hash passwords
if check_password_hash(stored_hash, user_password):

# ❌ PRIVILEGE ESCALATION - NEVER DO THIS
session['is_admin'] = True

# ✅ NEVER set privilege flags directly from user input

# ❌ XSS VULNERABILITY - NEVER DO THIS
return f"<div>{user_input}</div>"

# ✅ ALWAYS escape user input
from markupsafe import escape
return f"<div>{escape(user_input)}</div>"


⚠️ Development Warnings

Never commit expenses.db or venv/ - Add to .gitignore

Don't use debug=True in production - Fine for development though

Avoid circular imports - Import db functions inside routes if needed

Don't hardcode user IDs - Always use session['user_id'] for current user

Never trust request.form data - Always validate and sanitize

Don't forget to seed the database - Otherwise no data to test with

Avoid multiple database connections - Get fresh connection per request

Don't ignore test failures - Fix them before moving to next step

✅ Best Practices to Follow

Database

Always use parameterized queries

Use try/except for database operations

Close connections in finally or use context managers

Set row_factory = sqlite3.Row once in get_db()

## Authentication

Check session.get('user_id') on every protected route

Redirect to /login if user not authenticated

Clear session on logout (session.clear() or session.pop())

Use HTTP-only cookies (Flask default)

## Routes

Validate input before processing

Return proper HTTP status codes (401, 404, 500)

Use flash() for user feedback messages

Always redirect() after POST (Post/Redirect/Get pattern)

Use url_for() for internal links
