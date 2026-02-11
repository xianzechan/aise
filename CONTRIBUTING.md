# Contributing Guide

## Development Workflow

### Branching Strategy

We use Git Flow:
- `main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: Feature branches
- `hotfix/*`: Critical fixes

### Commit Messages

Follow conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Test additions/changes
- `refactor:` Code refactoring
- `ci:` CI/CD changes

### Development Setup

1. Fork and clone the repository
2. Create a virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run tests: `pytest tests/ -v`

### Code Style

- Use Black for formatting: `black src/ tests/`
- Follow Flake8 guidelines
- Type hints encouraged (MyPy compatible)

### Testing

- Write tests for all new features
- Maintain >80% code coverage
- Run tests before committing: `pytest tests/ -v`

### Pull Request Process

1. Create feature branch from `develop`
2. Make changes and commit
3. Ensure all tests pass
4. Update documentation if needed
5. Create PR to `develop` branch
6. Address review comments
7. Merge after approval
