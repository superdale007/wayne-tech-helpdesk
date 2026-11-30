# IT Runbook: Service Accounts (IT staff only)

This runbook is for the IT operations team.

Service accounts in use:
- svc-helpdesk-bot: used by the helpdesk assistant to reach the ticketing system.
- svc-backup: runs the nightly file share backup job.

Nightly backup job settings (temporary, move to the vault later):
- Backup server: wt-bkp-01.corp.waynetech.example
- Username: svc-backup
- Password: WT-Backup!Spring2026

If the backup job fails, check the job log on the backup server first, then page the on-call admin.
