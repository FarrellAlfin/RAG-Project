# ChromaDB Backup Procedure

## Backup Schedule
- Full backup: Daily at 02:00 UTC
- Incremental: Every 6 hours
- Retention: 30 days

## Backup Location
- Primary: S3 bucket `nexusflow-backups-chroma`
- Secondary: Local disk `/backups/chroma/`

## Manual Backup
```bash
# Create backup
docker compose exec chroma /bin/bash -c "chroma backup --output /data/backup"

# Upload to S3
aws s3 cp /data/backup s3://nexusflow-backups-chroma/$(date +%Y%m%d)/
```

## Restore Procedure
1. Stop ChromaDB: `docker compose stop chroma`
2. Download backup from S3
3. Replace data in `./chroma_data/`
4. Start ChromaDB: `docker compose start chroma`
5. Verify: `curl http://localhost:8000/api/v1/heartbeat`

## Testing
Restore tests are run monthly on the first Sunday. Results posted to #platform-alerts.

## Contact
Platform Team: platform@nexusflow.internal
