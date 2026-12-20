# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 4
# Question Number: 4.1

from datetime import datetime
from collections import Counter

# Generate sample server log file
logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:00 INFO User logged in",
    "2026-12-20 09:10:00 WARNING High memory usage detected",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:20:00 INFO Request processed",
    "2026-12-20 09:25:00 INFO User logged out",
    "2026-12-20 09:30:00 WARNING Disk space running low",
    "2026-12-20 09:35:00 ERROR File not found",
    "2026-12-20 09:40:00 INFO Backup completed",
    "2026-12-20 09:45:00 INFO Server running normally",
    "2026-12-20 09:50:00 WARNING Slow response detected",
    "2026-12-20 09:55:00 ERROR Network connection lost",
    "2026-12-20 10:00:00 INFO User logged in",
    "2026-12-20 10:05:00 INFO Data saved successfully",
    "2026-12-20 10:10:00 WARNING CPU usage high",
    "2026-12-20 10:15:00 ERROR Authentication failed",
    "2026-12-20 10:20:00 INFO Request completed",
    "2026-12-20 10:25:00 INFO Backup completed",
    "2026-12-20 10:30:00 WARNING Memory usage high",
    "2026-12-20 10:35:00 ERROR Server timeout"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Read and analyze log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

# Find five most frequent words
words = [
    word.strip(".,:").lower()
    for word in content.split()
]

word_count = Counter(words)
top_words = word_count.most_common(5)

# Generate report
report = f"""
SERVER LOG ANALYSIS REPORT
Date: {datetime.now()}

Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_characters}

Severity Details:
INFO: {severity_count['INFO']}
WARNING: {severity_count['WARNING']}
ERROR: {severity_count['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

with open("report.txt", "w") as file:
    file.write(report)

# Append execution timestamp
with open("audit.txt", "a") as file:
    file.write(
        "Report generated at: "
        + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        + "\n"
    )

print(report)
print("Report saved successfully in report.txt")
print("Execution timestamp saved in audit.txt")
