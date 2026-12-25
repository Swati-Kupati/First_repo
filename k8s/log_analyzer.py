
from collections import Counter
import re

# Read log file and remove UTF-8 BOM if present
try:
    with open("access.log", "r", encoding="utf-8-sig") as file:
        logs = file.readlines()
except FileNotFoundError:
    print("Error: access.log file not found.")
    exit()

total_requests = 0
error_404 = 0

pages = Counter()
ips = Counter()

for line in logs:
    match = re.match(
        r'(\S+) .*? "([A-Z]+) (\S+) HTTP/[\d.]+" (\d+)',
        line
    )

    if match:
        ip = match.group(1)
        page = match.group(3)
        status = match.group(4)

        total_requests += 1
        pages[page] += 1
        ips[ip] += 1

        if status == "404":
            error_404 += 1

print("\nLOG FILE ANALYSIS REPORT")
print("------------------------")

print("Total Requests:", total_requests)
print("404 Errors:", error_404)

print("\nMost Requested Pages:")
for page, count in pages.most_common():
    print(f"{page} : {count}")

print("\nTop IP Addresses:")
for ip, count in ips.most_common():
    print(f"{ip} : {count}")
