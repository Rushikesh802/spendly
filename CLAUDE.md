# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

| Task | Command |
|------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Run the app | `python app.py` (runs on http://localhost:5001) |
| Run tests | `pytest` |
| Lint | `pylint app.py` or `ruff check .` |

## Architecture

This is a **Spendly** personal expense tracking application built with Flask. The codebase follows a simple multi-step tutorial structure.

### Key directories

| Directory | Purpose |
|-----------|---------|
| `app.py` | Main Flask application with all routes and logic |
| `database/` | Database module (currently has placeholder docs in `db.py`) |
| `templates/` | Jinja2 HTML templates: `base.html`, `landing.html`, `terms.html`, `privacy.html`, plus auth templates |
| `static/css/style.css` | Tailwind-inspired custom CSS with CSS variables |
| `static/js/main.js` | Client-side interactivity (demo modal, mobile nav) |
| `requirements.txt` | Python dependencies: Flask, Werkzeug, pytest, pytest-flask |

### Route structure

| Route | Template | Status |
|-------|----------|--------|
| `/` | `landing.html` | Complete — hero section with dashboard preview |
| `/register` | `register.html` | Complete |
| `/login` | `login.html` | Complete |
| `/terms` | `terms.html` | Complete |
| `/privacy` | `privacy.html` | Complete |
| `/logout` | — | Placeholder — "coming in Step 3" |
| `/profile` | — | Placeholder — "coming in Step 4" |
| `/expenses/add` | — | Placeholder — "coming in Step 7" |
| `/expenses/<id>/edit` | — | Placeholder — "coming in Step 8" |
| `/expenses/<id>/delete` | — | Placeholder — "coming in Step 9" |

### Tutorial steps (from git history & comments)

The app was built incrementally across steps. Current gaps:

- **Step 1**: Implement `database/__init__.py` and `database/db.py` with `get_db()`, `init_db()`, `seed_db()`
- **Steps 3–6**: Profile, logout, and core CRUD routes (missing from `app.py`)
- **Step 7–9**: Expense add/edit/delete pages (currently return plain text responses)

### Testing

Run tests with `pytest`. Tests are in the standard pytest style — look for `test_*.py` files or add new ones. The `pytest-flask` plugin is available for Flask test client usage.

### Design notes

- Uses CSS custom properties (variables) in `static/css/style.css` for colors, spacing, and chart segments
- Hero section includes an animated spending trend chart and category donut chart
- Demo video modal with YouTube iframe, ESC to close, overlay click, and Escape handling
- Responsive layout: hero stacks vertically below 1024px, nav links hide below 600px
- Accessibility: aria labels on charts, modal dialog roles, reduced-motion media queries