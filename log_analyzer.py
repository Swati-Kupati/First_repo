import re
from collections import Counter

log_file = "access.log"

ip_addresses = []
requested_pages = []
error_404 = 0

try:
    with open(log_file, "r") as file:
        for line in file:
            match = re.search(
                r'^(\S+) \S+ \S+ \[.*?\] "\S+ (\S+) .*?" (\d{3})',
                line
            )

            if match:
                ip = match.group(1)
                page = match.group(2)
                status = match.group(3)

                ip_addresses.append(ip)
                requested_pages.append(page)

                if status == "404":
                    error_404 += 1

    print("LOG FILE ANALYSIS REPORT")
    print("------------------------")
    print("Total Requests:", len(requested_pages))
    print("404 Errors:", error_404)

    print("\nMost Requested Pages:")
    for page, count in Counter(requested_pages).most_common(5):
        print(page, ":", count)

    print("\nTop IP Addresses:")
    for ip, count in Counter(ip_addresses).most_common(5):
        print(ip, ":", count)

except FileNotFoundError:
    print("Error: access.log file not found.")
