# Hybrid Backup and Verified Recovery to Amazon S3

**Course:** NET-2220 Server Management, Milestone 3 · **Author:** Lewis Joseph Feik · **Date:** December 11, 2026

## What I Backed Up
I backed up the lab data folders from both of my AWS EC2 servers—the Linux server (`feik-linux`) and the Windows server (`feik-windows`)—into an Amazon S3 bucket so they had a safe offsite copy. I also backed up `record.txt` from my local on-prem Linux VM to S3, restored it onto my EC2 server, and confirmed the SHA-256 hashes matched, proving the file transferred cleanly.

## How I Restored It
* **Linux (`feik-linux`):** I pulled the files back down into `/srv` using `sudo` with the AWS CLI after hitting a permission denied error, and checked the folder with `ls` to make sure they landed.
* **Windows (`feik-windows`):** I loaded the AWS PowerShell tools with `Import-Module AWSPowerShell` after `Read-S3Object` wasn't recognized at first, then downloaded the files back onto the server.

## How the Hashes Proved It Worked
Before backing anything up, I generated SHA-256 hashes for the original files. After restoring them, I generated the hashes again and compared them—because every restored file's hash matched the original character-for-character, it showed that nothing was lost or corrupted during the backup or restore.

## Plain-English Summary for a Manager
> We successfully backed up critical files from both our Linux and Windows servers to secure cloud storage in AWS S3 and tested restoring them from scratch. Even after running into minor permission and tool-loading hiccups during recovery, we resolved both issues, restored all files intact, and verified the data was intact using SHA-256 hashes—confirming our recovery process works if a server ever goes down.

---

*Note: Claude guided me through the lab steps; I ran every command and verified every hash myself.*
