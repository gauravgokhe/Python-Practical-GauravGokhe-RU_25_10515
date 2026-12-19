# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator
# Generate a sample server log file (server.log) with at
# least 20 lines containing timestamps, severity levels (INFO,
# WARNING, ERROR), and messages. Using with
# statements and different file modes, parse the file to count
# total lines, words, characters, and each severity level; extract
# the top 5 most frequent words; write a formatted report to
# report.txt; and append an execution timestamp log to audit.txt.

from datetime import datetime
from collections import Counter
from pathlib import Path
import re

folder = Path(__file__).resolve().parent
messages = [
    ("INFO", "Server started successfully"),
    ("WARNING", "Server memory usage high"),
    ("ERROR", "Database connection failed"),
    ("INFO", "User login successful"),
    ("INFO", "Server request completed")
]

with open(folder / "server.log", "w", encoding="utf-8") as f:
    for i in range(20):
        level, message = messages[i % len(messages)]
        f.write(f"2026-12-19 10:{i:02}:00 {level} {message}\n")

with open(folder / "server.log", "r", encoding="utf-8") as f:
    content = f.read()

lines = content.splitlines()
severity = Counter(line.split()[2] for line in lines)
# Count all whitespace-separated tokens; find frequent actual words.
words = content.split()
top_words = Counter(re.findall(r"[A-Za-z]+", content.lower())).most_common(5)

report = f"""SERVER LOG ANALYSIS
Total lines: {len(lines)}
Total words: {len(words)}
Total characters (including newlines): {len(content)}
INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}
Top 5 frequent words:
"""
for word, count in top_words:
    report += f"{word}: {count}\n"

with open(folder / "report.txt", "w", encoding="utf-8") as f:
    f.write(report)

with open(folder / "audit.txt", "a", encoding="utf-8") as f:
    f.write(f"{datetime.now().isoformat(timespec='seconds')} - Report generated\n")

print(report)
