import re
import time
from collections import defaultdict

LOG_FILE = "ssh_auth.log"
PATTERN = re.compile(r"Failed password for (\S+) from (\S+) port (\d+)")

WINDOW_SECONDS = 60
THRESHOLD = 5

#ip -> list of timestamps of failed attempts
attempt_times = defaultdict(list)

def check_alert(ip):
    now = time.time()
    # evict entries outside the window
    attempt_times[ip] = [t for t in attempt_times[ip] if  now - t < WINDOW_SECONDS]
    attempt_times[ip].append(now)

    count = len(attempt_times[ip])
    if count >= THRESHOLD:
        print(f"[ALERT] {ip} had {count} failed attempts in {WINDOW_SECONDS}s")


with open(LOG_FILE, "r") as f:
     f.seek(0, 2)
     while True:
        line = f.readline()
        if not line:
            time.sleep(0.5)
            continue
        match = PATTERN.search(line)
        if match:
           user, ip, port = match.groups()
           print(f"[MATCH] user={user} ip={ip} port={port}")
           check_alert(ip)

