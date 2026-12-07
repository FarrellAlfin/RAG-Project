# Access Control Policy

## Principle of Least Privilege
All users and services are granted the minimum access necessary to perform their functions.

## Access Levels
| Level | Description | Examples |
|-------|-------------|----------|
| Admin | Full system access | Platform engineers, security |
| Developer | Code and deployment access | Software engineers |
| Viewer | Read-only access | Product, support, stakeholders |
| Customer | Own data only | End users |

## Access Reviews
- Quarterly review of all privileged access
- Immediate revocation upon employee termination
- Monthly audit of access logs
- Quarterly certification by managers

## Multi-Factor Authentication
MFA is required for:
- All production systems
- All admin accounts
- All remote access
- All customer data access

Supported MFA methods: TOTP (Authy, Google Authenticator), WebAuthn (YubiKey)

## Contact
Security: security@nexusflow.internal
