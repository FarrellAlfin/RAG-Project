# NexusFlow Frequently Asked Questions

## How do I reset my password?
Go to Settings → Security → Change Password. If you are locked out, contact your team admin to issue a temporary reset token.

## Can NexusFlow run fully offline?
Yes. The embedding model (bge-small-en-v1.5), vector database (ChromaDB), and local LLM can all run on CPU without internet access. You only need network for initial model download.

## What is the maximum file size for document ingestion?
Individual markdown files are limited to 5 MB. Larger documents should be split into multiple files before ingestion.

## How do I add a new integration?
1. Create a new connector class in `src/integrations/`
2. Register it in `src/integrations/registry.py`
3. Add authentication tests and documentation

## Where are logs stored?
Application logs are written to `/var/log/nexusflow/app.log`. Vector store logs go to `chroma/logs/`.
