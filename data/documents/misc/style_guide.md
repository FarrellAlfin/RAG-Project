# NexusFlow Code Style Guide

## Python
- Follow PEP 8
- Line length: 88 characters (black default)
- Type hints required for all public functions
- Docstrings: Google style
- Linter: ruff
- Type checker: mypy (strict mode)

## Example
```python
def process_workflow(workflow_id: UUID) -> WorkflowResult:
    '''Process a workflow and return the result.'''
    ...
```

## Commit Messages
- Use conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`
- Imperative mood: "Add feature" not "Added feature"
- Max 50 characters for subject line
- Reference issue numbers: `Closes #123`

## Documentation
- All public APIs must be documented
- Keep docs in `/docs` folder
- Update docs with every user-facing change

## Contact
Engineering: eng@nexusflow.internal
