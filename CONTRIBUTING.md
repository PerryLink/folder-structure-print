# Contributing to folder-structure-print

Thank you for your interest in contributing to this project.

## Maintenance Status

This project is currently maintained by **one primary maintainer**, PerryLink. Community contributions are welcome, especially for bug fixes, documentation improvements, tests, and focused CLI enhancements.

## How to Report a Bug

Please open a GitHub Issue and include the following information:

```md
## Summary
A clear and short description of the bug.

## Environment
- OS:
- Python version:
- folder-structure-print version:

## Steps to Reproduce
1.
2.
3.

## Expected Behavior

## Actual Behavior

## Minimal Reproducible Example

## Logs / Screenshots
```

Good bug reports are specific, reproducible, and limited to one problem.

## Local Development Setup

```bash
git clone https://github.com/PerryLink/folder-structure-print.git
cd folder-structure-print
python -m venv .venv
. .venv/Scripts/activate
pip install -e .
pip install pytest pytest-cov black build
```

You can also run the package directly from source:

```bash
PYTHONPATH="./src" python -m folder_structure_print .
```

## Code Style and Quality

Please follow these rules before submitting changes:

- Follow **PEP 8**
- Keep changes small and focused
- Add or update tests for behavior changes
- Make sure existing tests still pass
- Format code before opening a Pull Request

Recommended commands:

```bash
python -m black src tests
python -m pytest -q
python -m pytest --cov=src/folder_structure_print --cov-report=term-missing
```

## Pull Request Process

1. Fork the repository
2. Create a focused feature or fix branch
3. Make a small, clear change
4. Add or update tests
5. Run formatting and test commands locally
6. Open a Pull Request with a clear summary

A strong Pull Request should explain:

- What changed
- Why it changed
- How it was tested
- Whether there is any breaking behavior

## What Contributions Are Most Helpful

- Bug fixes
- Better edge-case handling
- Documentation improvements
- Cross-platform compatibility fixes
- Test coverage improvements

## Contact

For security-sensitive or business-related communication:

- novelnexusai@outlook.com

## Final Note

If you find this project helpful, please give it a ⭐️ Star!
