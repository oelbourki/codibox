# Contributing to Codibox

Thank you for your interest in contributing to Codibox! This document provides guidelines and instructions for contributing.

## Development Setup

1. **Fork and clone the repository**:
   ```bash
   git clone https://github.com/your-username/codibox.git
   cd codibox
   ```

2. **Install in development mode**:
   ```bash
   make install-dev
   # Or manually:
   pip install -e ".[dev]"
   pip install pre-commit
   pre-commit install
   ```

3. **Run tests**:
   ```bash
   make test
   ```

## Code Quality

Before submitting a pull request, ensure:

- [ ] Code is formatted: `make format`
- [ ] Linting passes: `make lint`
- [ ] Type checking passes: `make type-check`
- [ ] Tests pass: `make test`
- [ ] All checks pass: `make check`

You can run all checks at once:
```bash
make ci
```

## Pre-commit Hooks

Pre-commit hooks automatically check your code before each commit. They run:
- Code formatting (ruff format)
- Linting (ruff check)
- Type checking (mypy)
- Basic file checks

To run manually:
```bash
pre-commit run --all-files
```

## Pull Request Process

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** and commit:
   ```bash
   git commit -am "Add feature: description"
   ```

3. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create a Pull Request** on GitHub with:
   - Clear description of changes
   - Reference to any related issues
   - Screenshots/examples if applicable

## Code Style

- Follow PEP 8 style guide
- Use `ruff` for code formatting and linting (line length: 127)
- Type hints are encouraged but not required
- Add docstrings for public functions/classes

## Testing

- Add tests for new features
- Ensure existing tests still pass
- Test both Docker and Host backends if applicable

## Questions?

Feel free to open an issue for questions or discussions!
