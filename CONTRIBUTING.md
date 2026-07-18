# Contributing to Brave Trace

Thank you for your interest in contributing to Brave Trace! Here are some instructions on how to set up development and suggest improvements.

## Development Setup

1. Clone the repository and navigate into it.
2. It is recommended to create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the package in editable mode with development dependencies:
   ```bash
   pip install -e .
   ```
4. Verify tests run successfully:
   ```bash
   python -m unittest discover tests
   ```

## Workflow

1. Fork the repo and create your branch from `main`.
2. Ensure you add unit tests for any bug fixes or new features.
3. Verify that all tests pass.
4. Open a Pull Request!
