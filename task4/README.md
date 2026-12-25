# Task 4: Incident Runbook and Rehearsal

- [Runbook](RUNBOOK.md)
- [Rehearsal log](rehearsal_log.txt)
- [Evidence](evidence/)

All testing was done only on my own isolated lab.

## Rehearsed alerts
brute-force and new-ip-login. The suspicious-web steps are written but were not rehearsed.

## Steps that were hard to follow
1. Blocking the IP failed because iptables was not installed. I installed it, tested the block, and added a check to the runbook.
2. The new password did not match, but I still unlocked the account with the old one. I changed the password, tested it, and added a warning to the runbook.

## What I did and why
I wrote a short runbook and followed it against a simulated attack to find steps that fail in practice.
