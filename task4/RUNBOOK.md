# SmileCare Incident Runbook
For the clinic's IT lead. Replace IP and USERNAME with the values in the alert.
Never block your own IP address.
Before you start: run `sudo iptables -L -n`. If the command is not found, run `sudo apt install -y iptables`.

## Alert 1: brute-force
1. Confirm: `sudo grep "Failed password" /var/log/auth.log | grep IP`
   Check for a success: `sudo grep "Accepted" /var/log/auth.log | grep IP`
2. Collect evidence:
   `mkdir -p evidence`
   `sudo grep IP /var/log/auth.log > evidence/bruteforce.log`
   `sha256sum evidence/bruteforce.log`
3. Contain: `sudo iptables -I INPUT -s IP -j DROP`
4. Notify: tell the clinic manager the time, IP, accounts tried and whether any login succeeded.
5. Recover: if a login succeeded, follow Alert 2. When safe, remove the block: `sudo iptables -D INPUT -s IP -j DROP`

## Alert 2: new-ip-login
1. Confirm: `sudo grep "Accepted" /var/log/auth.log | grep USERNAME`
   Ask the user whether it was them. If yes, record it and close.
2. Collect evidence:
   `mkdir -p evidence`
   `sudo grep USERNAME /var/log/auth.log > evidence/newip.log`
   `sha256sum evidence/newip.log`
3. Contain: `sudo usermod -L -e 1 USERNAME`
   End their sessions: `sudo pkill -KILL -u USERNAME`
4. Notify: tell the clinic manager and the account owner.
5. Recover: `sudo passwd USERNAME` then `sudo usermod -U -e "" USERNAME`
   Unlock only after you see "password updated successfully". Then check that the old password fails.

## Alert 3: suspicious-web
1. Confirm: `sudo grep IP /var/log/nginx/access.log`
   A 200 status needs a closer look, but does not prove the attack worked.
2. Collect evidence:
   `mkdir -p evidence`
   `sudo grep IP /var/log/nginx/access.log > evidence/web.log`
   `sha256sum evidence/web.log`
3. Contain: `sudo iptables -I INPUT -s IP -j DROP`
4. Notify: tell the clinic manager what was requested and when.
5. Recover: check that no sensitive file was served, then remove the block: `sudo iptables -D INPUT -s IP -j DROP`