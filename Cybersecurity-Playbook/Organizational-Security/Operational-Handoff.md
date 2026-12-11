# Operational Handoff of an Integrated Windows and Linux Environment

**Course:** NET-2220 Server Management, Final Deliverable · **Author:** Lewis Joseph Feik · **Date:** December 11, 2026
**Knowledge area:** Organizational Security · **Crosscutting concepts:** Systems Thinking, Risk, Availability, Responsible AI

## Non-technical summary

We currently have two separate web servers running in the cloud, one on Linux and one on Windows, both hosting our team web pages and shared files. To keep them protected, we put virtual firewall rules in front of each server, so the web pages and administrative access are locked down strictly to my own internet connection, and each person's account can only reach the files it needs. Our files are copied to separate cloud storage, and I have tested getting them back and confirmed the restored copies match the originals exactly. If one of the web services ever stops responding, I have an automated check I can run to spot the failure right away, then restart the web service, or restore its files onto a fresh replacement server if the machine itself crashes.

## What was handed off

| Area | Summary |
|---|---|
| Environment | One Amazon Linux 2023 server (nginx) and one Windows Server 2022 server (IIS and a read-only file share) on AWS EC2, plus an S3 bucket for backups. Both servers reach S3 through an instance role, so no access keys are stored on them. |
| Access | Role groups: readers can only read Published; operators can also change Working; a retired account is kept but cannot sign in. |
| Network | Each service is allowed in two layers: an AWS security group limited to my /32 address, and the host firewall (firewalld on Linux, Windows Defender Firewall on Windows). |
| Recovery | Tested runbooks restore files from S3 on both servers; SHA-256 hashes prove the restored files match the originals. |
| Monitoring | A backup-and-check script on each server backs up to S3, checks the web service and disk space, and prints PASS (exit 0) or FAIL with the reason (exit 1). |

## Retest results

All 24 retests passed with fresh captures on or after December 7: ten identity tests, four service tests, four network tests, two restores and four script runs (PASS and FAIL on each server).

![Windows: m1reader reads the Published share but is denied when writing](handoff-share-reader-denied.png)

![Linux: the check script detects that nginx is stopped and exits with code 1](handoff-script-detects-failure.png)

![Windows: every restored copy of notice.txt matches the original SHA-256 hash](handoff-restore-hashes-match.png)

## Known limitations and next steps

- Scripts are run by hand. Next step: schedule them (cron or a systemd timer, Task Scheduler) and alert on exit code 1.
- One server of each kind is a single point of failure. Next step: multiple instances across Availability Zones behind a load balancer.
- Old IP rules are still in the security groups. Next step: remove them, or close SSH and RDP and use AWS Systems Manager Session Manager.
- The web pages use plain HTTP. Next step: add a TLS certificate and redirect port 80 to HTTPS.

## AI use

Claude guided me through the lab steps and helped me organize this page from my own evidence record. I ran every command, verified every result and hash myself, and corrected the AI's mistakes when the output showed them. Full details are in the AI section of my Final evidence record.

## Related artifacts

- [Milestone 1: Role-Based Access Baseline](../System-Security/Role-Based-Access-Baseline.md)
- [Milestone 2: Secured Web and File Services](../Connection-Security/Secured-Web-and-File-Services.md)
- [Milestone 3: Hybrid Backup and Verified Recovery](../Data-Security/Backup-and-Recovery.md)

All public IP addresses, instance IDs and account details are removed from this page.
