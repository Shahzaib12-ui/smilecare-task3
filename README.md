# Task 3: Simulated Attacks and Log Capture (SmileCare Dental Clinic)

**All testing was done only on my own isolated lab. No other system was scanned or tested.**

## Lab setup
- Ubuntu on WSL2 on my own Windows laptop
- SSH on 127.0.0.1:22 and nginx on 127.0.0.1:8080 (localhost only)
- Traditional syslog timestamps; SSH PerSourcePenalties turned off so repeated failures are not blocked
- Test user `labuser` with a throwaway password
- Loopback addresses 127.0.0.1, .2 and .3 stand in for different source IPs

## Commands
    sudo truncate -s 0 /var/log/auth.log /var/log/nginx/access.log
    bash simulate.sh
    sudo grep sshd /var/log/auth.log > logs/attack_auth.log
    sudo cat /var/log/nginx/access.log > logs/attack_access.log
    python3 detect.py logs/attack_auth.log logs/attack_access.log | tee output/alerts.txt

## Results
| Attack | Rule | Fired |
|---|---|---|
| 12 failed SSH logins from 127.0.0.2 | brute-force (5 in 60 seconds) | Yes |
| Login from a new IP, 127.0.0.3 | new-ip-login | Yes |
| 6 suspicious web requests | suspicious-web | Yes, all 6 |

The two requests that returned 200 only received the default nginx page. They did not exploit anything.

## What I did and why
I attacked my own lab to check that the detection rules work on real logs, not only generated ones. I updated detect.py to read the log files given on the command line and to accept both timestamp formats.

## Alert output
    ALERT new-ip-login: labuser from 127.0.0.3 at Dec 22 10:41:09
    ALERT brute-force: 127.0.0.2, 12 failures in total
    ALERT suspicious-web: 127.0.0.2 GET /admin HTTP/1.1
    ALERT suspicious-web: 127.0.0.2 GET /wp-login.php HTTP/1.1
    ALERT suspicious-web: 127.0.0.2 GET /.env HTTP/1.1
    ALERT suspicious-web: 127.0.0.2 GET /phpmyadmin HTTP/1.1
    ALERT suspicious-web: 127.0.0.2 GET /?id=1%27%20OR%201=1-- HTTP/1.1
    ALERT suspicious-web: 127.0.0.2 GET /?file=../../etc/passwd HTTP/1.1

## Sample log lines
    Dec 22 10:40:30 DESKTOP-BU81MV1 sshd-session[1964]: Failed password for invalid user admin from 127.0.0.2 port 34331 ssh2
    Dec 22 10:40:33 DESKTOP-BU81MV1 sshd-session[1968]: Failed password for invalid user admin from 127.0.0.2 port 55375 ssh2
    Dec 22 10:40:37 DESKTOP-BU81MV1 sshd-session[1975]: Failed password for invalid user admin from 127.0.0.2 port 47375 ssh2
    Dec 22 10:41:07 DESKTOP-BU81MV1 sshd-session[2021]: Accepted password for labuser from 127.0.0.1 port 50657 ssh2
    Dec 22 10:41:09 DESKTOP-BU81MV1 sshd-session[2102]: Accepted password for labuser from 127.0.0.3 port 50571 ssh2

## Task 4
- [Runbook](task4/RUNBOOK.md)
- [Rehearsal log](task4/rehearsal_log.txt)
- [Notes on hard steps](task4/README.md)
