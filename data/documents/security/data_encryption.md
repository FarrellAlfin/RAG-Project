# Data Encryption Standards

## Encryption at Rest
All data at rest is encrypted using AES-256:
- PostgreSQL: Transparent Data Encryption (TDE)
- ChromaDB: Disk-level encryption via LUKS
- S3 backups: SSE-S3 encryption
- Backups: Encrypted with customer-managed keys

## Encryption in Transit
All traffic is encrypted using TLS 1.2 or higher:
- API traffic: TLS 1.3 with HSTS
- Internal service communication: mTLS
- Database connections: TLS enforced
- Webhook deliveries: HTTPS only

## Key Management
- Encryption keys managed through AWS KMS
- Key rotation: Every 90 days
- Access to keys: Restricted to Security team
- Audit logs: All key access logged

## Password Storage
User passwords are hashed using bcrypt with cost factor 12.

## Contact
Security: security@nexusflow.internal
