# Your First Pull Request

## Prerequisites
- Development environment set up
- Access to GitHub repository
- Slack access to #code-review

## Process
1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Write code following our style guide
3. Add tests for new functionality
4. Update documentation if needed
5. Run tests: `python -m pytest tests/`
6. Commit and push: `git push origin feature/your-feature-name`
7. Open a pull request on GitHub
8. Request review from your squad lead

## PR Checklist
- [ ] Tests pass locally
- [ ] Code follows style guide (ruff, mypy)
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Reviewers assigned

## Review Process
1. Automated checks run (CI/CD)
2. Peer review (1-2 reviewers)
3. Address feedback
4. Squash merge upon approval
5. Branch deleted automatically

## Tips
- Keep PRs small (under 400 lines if possible)
- Write clear PR descriptions
- Link to related issues
- Ask questions early if stuck

## Support
Engineering Manager: eng-mgr@nexusflow.internal
Slack: #code-review
