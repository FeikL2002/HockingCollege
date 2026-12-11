# Secured Web and File Services on Windows Server and Linux

**Course:** NET-2220 Server Management, Milestone 2 · **Author:** Lewis Joseph Feik · **Date:** December 11, 2026
**Knowledge area:** Connection Security

## Non-technical summary

We have set up and secured two cloud servers, one Linux (feik-linux) and one Windows (feik-windows), to host our internal web pages and shared team files. Both servers host our web pages and include dedicated storage for file sharing, structured so that staff can edit drafts in a Working folder while everyone else can safely view approved files like notice.txt in a read-only Published folder without accidentally changing them. To keep everything secure, access is locked down so that only my specific IP address can connect to the servers over the internet. Everything is also protected by two separate layers of firewall security: an outer cloud firewall (AWS security groups) that blocks unauthorized outside traffic before it ever reaches the servers, and an inner built-in firewall on each server acting as a second line of defense.

## Overview

Two AWS EC2 servers, one Amazon Linux running nginx and one Windows Server running IIS, each serve a team web page. The Windows server also publishes a read-only file share. Access is controlled in layers: an AWS security group at the cloud edge, a host firewall inside each operating system, and share and NTFS permissions on the files.

## Procedure

1. Deploy the web service on each server and confirm it answers locally (`curl http://localhost`, `Invoke-WebRequest http://localhost`).
2. Restrict each AWS security group so HTTP (80), SSH (22) and RDP (3389) are allowed only from my own /32 address.
3. Enable the host firewall: firewalld with the `http` service on Linux, and Windows Defender Firewall on Windows.
4. Prove each control: test an allowed request from my laptop, block it, test again, then restore it and retest.
5. Share the Published folder with Read for the reader group, then test read and write as the test accounts.
6. Run read-only health scripts (`m2_health.sh`, `m2_health.ps1`) to confirm services, disk space and listening ports.

## Results

| Control | Allowed | Blocked | Restored |
|---|---|---|---|
| AWS security group | Page loads from my /32 | Times out after my IP changed | Loads after Source set to My IP |
| Linux firewalld | Page loads | Times out after `--remove-service=http` | Loads after `--reload` |
| Windows Defender Firewall | Page loads | Times out with the `M2 Block HTTP` rule | Loads after the rule is removed |
| Published share | Read succeeds for both users | Write denied for both users | (intended result) |

![Linux firewall: request fails while http is removed, then loads after reload](linux-firewall-denied-restored.png)

![Windows Defender Firewall: M2 Block HTTP inbound rule on port 80](windows-firewall-block-rule.png)

![Security group inbound rules limited to my /32 address (addresses and IDs removed)](linux-security-group-rules.png)

## Explanation

Incoming traffic has to pass through two separate security layers before it reaches the web server, and both layers must allow it. The AWS security group is the outer fence. It controls traffic at the cloud network level before it reaches the virtual machine. The host firewall is the inner door. It runs inside the operating system itself. When I added the M2 Block HTTP inbound rule, Windows dropped the port 80 packets before IIS could respond, even though the security group allowed them.

On the share, m1operator can change files inside the Working folder directly on the server, but gets blocked in Published because Windows checks two sets of rules over a network, the folder's NTFS permissions and the share's permissions, and always goes with whichever one is stricter. The Published share is set to Read only, which blocks any changes coming through the network.

## Troubleshooting example

My Mac's public IP changed, so it no longer matched the old /32 HTTP rule in both security groups, and AWS silently dropped my requests. curl on the server itself still worked, which proved the web service was fine and the problem was at the network perimeter. I updated the HTTP rules' Source to My IP, and both pages loaded again.

## Evidence and AI assistance

Evidence is in my NET-2220 cumulative record (Milestone 2, IDs M2-N4 to M2-N15, M2-H1 to M2-H3, M2-T3 and M2-T4). Claude helped me talk through the concepts, organize my explanations, draft the two read-only health scripts, and lay out the Overview, Procedure and Results sections of this page from my own lab record. The Explanation and Troubleshooting sections are my own words from that record. I ran and checked every result myself, and caught that the first Windows health script checked the wrong service.

## Limitations

- Security group rules are tied to one home IP. When it changes, access breaks until the rules are updated.
- Older rules from previous IPs were left in the security groups and should be removed.
- Web traffic is plain HTTP on port 80, not encrypted HTTPS.

All public IP addresses, instance IDs and account details are removed from this page.
