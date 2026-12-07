# Common Customer Issues

## Issue: Workflow not triggering
**Symptoms**: Scheduled workflow does not run at expected time
**Common Causes**:
- Cron expression syntax error
- Workflow paused or disabled
- Worker service down
- Timezone mismatch

**Resolution**:
1. Check workflow status in dashboard
2. Verify cron expression: `crontab -l`
3. Check worker logs: `docker compose logs worker`
4. Resume workflow if paused

## Issue: Embedding model not loading
**Symptoms**: Search returns no results, error in logs
**Common Causes**:
- Model not downloaded (first run requires internet)
- Insufficient disk space (< 1 GB available)
- TRANSFORMERS_OFFLINE set without cached model

**Resolution**:
1. Check disk space: `df -h`
2. Verify model cache: `ls ~/.cache/huggingface/hub`
3. Download model: `python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('BAAI/bge-small-en-v1.5')"`

## Issue: Slow search results
**Symptoms**: Semantic search takes > 5 seconds
**Common Causes**:
- Large document collection (> 10k chunks)
- Low k value returning too few results
- Embedding model on CPU (no GPU)

**Resolution**:
1. Increase k value in search query
2. Consider adding GPU for embedding inference
3. Archive old or unused documents

## Contact
Support: support@nexusflow.internal
