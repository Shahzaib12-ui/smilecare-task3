import re, sys
from datetime import datetime

auth_log, web_log = sys.argv[1], sys.argv[2]

def parse_time(t):
    if 'T' in t:
        return datetime.fromisoformat(t)
    return datetime.strptime(f'2026 {t}', '%Y %b %d %H:%M:%S')

fails, seen = {}, {}
for line in open(auth_log, errors='ignore'):
    m = re.search(r'^(\S+T\S+|\w{3}\s+\d+ [\d:]+).*(Failed|Accepted) password for (?:invalid user )?(\S+) from (\S+)', line)
    if not m:
        continue
    t, result, user, ip = m.groups()
    if result == 'Failed':
        fails.setdefault(ip, []).append(parse_time(t))
    else:
        if user in seen and ip not in seen[user]:
            print(f'ALERT new-ip-login: {user} from {ip} at {t}')
        seen.setdefault(user, set()).add(ip)

for ip, times in fails.items():
    for i in range(len(times) - 4):
        if (times[i+4] - times[i]).total_seconds() <= 60:
            print(f'ALERT brute-force: {ip}, {len(times)} failures in total')
            break

bad = r'/admin|wp-login|\.env|phpmyadmin|%27|union.+select|\.\./'
for line in open(web_log, errors='ignore'):
    if re.search(bad, line, re.I):
        print('ALERT suspicious-web:', line.split('"')[0].split()[0], line.split('"')[1])
