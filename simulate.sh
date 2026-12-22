#!/bin/bash
# Run ONLY on my own lab machine. All targets are localhost.
OPTS="-o StrictHostKeyChecking=no -o PubkeyAuthentication=no -o NumberOfPasswordPrompts=1"

echo "Failed logins..."
for user in admin root reception labuser; do
  for i in 1 2 3; do
    sshpass -p wrongpass ssh $OPTS -b 127.0.0.2 $user@127.0.0.1 exit
  done
done

echo "Successful logins..."
sshpass -p LabPass123 ssh $OPTS -b 127.0.0.1 labuser@127.0.0.1 exit
sshpass -p LabPass123 ssh $OPTS -b 127.0.0.3 labuser@127.0.0.1 exit

echo "Suspicious web requests..."
for path in /admin /wp-login.php /.env /phpmyadmin "/?id=1%27%20OR%201=1--" "/?file=../../etc/passwd"; do
  curl -s -o /dev/null --interface 127.0.0.2 "http://127.0.0.1:8080$path"
done
echo "Done"
