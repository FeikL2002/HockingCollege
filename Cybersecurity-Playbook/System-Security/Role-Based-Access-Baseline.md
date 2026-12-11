# Role-Based Access Baseline on Windows Server and Linux (AWS EC2)

**Course:** NET-2220 Server Management, Milestone 1 · **Author:** Lewis Joseph Feik · **Date:** December 11, 2026
**Knowledge area:** System Security

## Overview

Two AWS EC2 servers, one Amazon Linux (feik-linux) and one Windows Server 2022 (feik-windows), each get the same role-based access baseline. Three local accounts represent three roles: **m1reader** can only read published files, **m1operator** can edit drafts, and **m1retired** is a former user who must not be able to sign in. Access comes from group membership and folder permissions, not from individual user grants.

## Procedure

1. Create the role groups (`m1readers` and `m1operators` on Linux, `M1-Readers` and `M1-Operators` on Windows) and the three accounts, then add each account to its group.
2. Create a **Published** folder (read-only for readers) and a **Working** folder (modify for operators only).
3. Set permissions: Linux uses group ownership with modes 2750 and 2770; Windows uses NTFS with `icacls` (Readers RX on Published, Operators M on Working).
4. Deprovision the retired account without deleting it: on Linux it is locked, expired and given `/sbin/nologin`; on Windows it is disabled.
5. Prove the baseline with ten access tests, each run as the account being tested.

Baseline scripts: [m1_linux_baseline.sh](m1_linux_baseline.sh) and [m1_windows_baseline.ps1](m1_windows_baseline.ps1). The Windows script prompts for the test password and stores none.

## Results

| # | Server | Test | Expected | Result |
|---|---|---|---|---|
| 1 | Linux | Reader reads Published | Notice prints | Passed |
| 2 | Linux | Reader writes Published | Permission denied | Passed |
| 3 | Linux | Reader opens Working | Permission denied | Passed |
| 4 | Linux | Operator writes Working | draft.txt created | Passed |
| 5 | Linux | Retired user signs in | Account not available | Passed |
| 6 | Windows | Reader reads Published | Notice prints | Ran as Administrator, not verified |
| 7 | Windows | Reader writes Published | Access denied | Ran as Administrator, not verified |
| 8 | Windows | Reader opens Working | Access denied | Not captured |
| 9 | Windows | Operator writes Working | draft.txt created | Ran as Administrator, not verified |
| 10 | Windows | Retired user signs in | Account disabled | Passed |

![Linux: folder owners and modes, group memberships, and the expired m1retired account](m1-linux-roles-and-folders.png)

![Linux: m1reader is denied when writing to Published](m1-linux-reader-write-denied.png)

![Windows: icacls shows M1-Readers RX on Published and M1-Operators M on Working](m1-windows-folder-permissions.png)

![Windows: m1retired is blocked with "Account restrictions are preventing this user from signing in"](m1-windows-retired-blocked.png)

## Explanation

On Linux, m1reader could read Published because that account belongs to the m1readers group, which has read permission there. The m1readers group lacked write permission on that folder, so the write was blocked, and the reader couldn't see inside Working because Working belongs to m1operators. The operator had write access through the m1operators group and could create the draft.

On Windows, when I tried to launch PowerShell under the m1retired account, Windows blocked it with "Account restrictions are preventing this user from signing in." Get-LocalUser shows Enabled: False. Disabling an account leaves its profile files and SID intact for auditing or future recovery, while blocking all logins. This is cleaner than deleting the account, which could break file ownership or audit trails, or leaving it active as a security risk.

Tests 6, 7 and 9 ran under the Administrator account instead of the actual test users, so they don't verify the folder permissions, because Administrator has full access to the entire system. They only confirm that the folders and files exist.

## Troubleshooting example

When I tried to run commands as m1operator on Windows Server, authentication failed. I had tried to reset the test password to a short, simple one, and Windows rejected it under its password rules, so the password never changed. I logged in as Administrator, reset the password with Set-LocalUser to one that meets the rules, and confirmed the m1operator PowerShell window opened. To undo it, I could run Set-LocalUser again, force a reset at next logon, or disable the account with Disable-LocalUser.

## Local accounts versus AWS IAM

Local server accounts like m1operator live inside the operating system and control who can sign in to that one server and read or write its files. AWS IAM works at the AWS account level and controls who can launch, stop or delete instances, edit security groups and roles, or decrypt the Administrator password. An IAM user is a permanent identity with long-term credentials, while a role like LabInstanceProfile is assumed by a service such as EC2 to reach S3 with short-lived automatic credentials. m1reader gets read-only access because an account should only get the minimum permissions it needs. AWS secures the data centers, hardware and hypervisor; I am responsible for OS updates, accounts, file permissions, and security group and firewall rules.

## Evidence and AI assistance

Evidence is in my NET-2220 cumulative record (Milestone 1, IDs M1-C1 to M1-C3 and M1-T1 to M1-T10). Claude helped me talk through how accounts and permissions work, gave me the access-test commands and the Set-LocalUser command, and laid out the Overview, Procedure and Results sections of this page from my own lab record. The Explanation, Troubleshooting and IAM sections are my own words from that record, shortened. I ran every command and check on the servers myself.

## Limitations

- Windows tests 6, 7 and 9 need to be rerun as m1reader and m1operator, and Test 8 needs to be captured.
- The test accounts share one test password, which is fine for a lab but not for real users.

All public IP addresses, instance IDs and account details are removed from this page.
