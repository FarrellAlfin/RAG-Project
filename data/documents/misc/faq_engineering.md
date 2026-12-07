# Engineering FAQ

## Q: What programming languages do you use?
**A**: Primarily Python for backend, TypeScript for frontend. Shell scripts for automation.

## Q: How are deployments done?
**A**: All deployments go through GitHub Actions. Production requires manual approval.

## Q: What database do you use?
**A**: PostgreSQL 15 for application data, ChromaDB for vector embeddings.

## Q: Do you use AI/ML?
**A**: Yes! Our RAG system uses BAAI/bge-small-en-v1.5 embeddings and local LLMs via Ollama.

## Q: How do I get access to production?
**A**: Request access through your manager. Approved by Security team. MFA required.

## Q: What's the on-call rotation?
**A**: Primary and secondary on-call rotate weekly. Platform team handles infrastructure, AI team handles RAG issues.

## Q: How do I report a bug?
**A**: Create an issue in GitHub with labels: bug, priority, component.

## Q: Where is documentation?
**A**: Internal wiki: https://wiki.nexusflow.internal. API docs: http://localhost:8000/docs.

## Contact
Engineering: eng@nexusflow.internal
