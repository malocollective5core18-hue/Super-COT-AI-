# Production readiness checklist
Rules: `- [x]` needs `(evidence: ...)`. `- [~]` needs `N/A` plus a reason. Unchecked items fail `seos.py readiness --release`.

## Authentication
- [ ] Credentials stored hashed with a modern algorithm; session/token expiry defined
## Authorization
- [ ] Every protected route/action has a server-side permission check, tested
## Tenant isolation
- [ ] A user in tenant A cannot read or write tenant B data, tested
## Input validation
- [ ] All external input validated server-side; errors do not leak internals
## Secrets management
- [ ] No secrets in the repository or logs; rotated and loaded from the environment or a vault
## Database integrity
- [ ] Constraints and migrations tested; rollback procedure written
## API security
- [ ] Rate limiting, authentication and CORS reviewed; contracts match implementation
## File upload security
- [ ] Type, size and content checks; stored outside the web root; malware scanning decision recorded
## Logging and monitoring
- [ ] Errors and security events logged without sensitive data; alerts defined
## Backup and recovery
- [ ] Backups run and a restore was rehearsed
## Performance
- [ ] Load or latency targets from the SRS measured
## Deployment configuration
- [ ] Config per environment; deployment and rollback documented and rehearsed
## Failure recovery
- [ ] Dependency outage and partial-failure behaviour tested
