# Test Documentation Project

A sample project demonstrating automatic documentation generation on commits.

## Project Structure

```
test-repo/
├── README.md
├── main.py
├── utils.py
├── auth.py
├── api/
│   └── routes.py
├── models/
│   └── user.py
└── tests/
    ├── test_main.py
    ├── test_utils.py
    └── test_auth.py
```

## Files Description

- **main.py** - Main application entry point
- **utils.py** - Utility functions (greet, factorial)
- **auth.py** - Authentication module
- **api/routes.py** - API route definitions
- **models/user.py** - User data model
- **tests/** - Test suite

## How to Use

1. Clone this repo
2. Install dependencies: `pip install requests`
3. Run main.py: `python main.py`
4. Run tests: `python -m pytest tests/`

## Automatic Documentation

Documentation is automatically generated on each commit via git hooks.
