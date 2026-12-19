# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 4 | Question: 4.1

import os
import random
import datetime
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

MESSAGES = {
    "INFO": [
        "Server started on port 8080",
        "User login successful for account admin",
        "Request processed successfully in 120 ms",
        "Cache refreshed successfully",
        "Database connection established",
        "Scheduled backup completed successfully",
    ],
    "WARNING": [
        "High memory usage detected on server node",
        "Response time exceeded threshold for request",
        "Disk space running low on volume",
        "Deprecated API endpoint called by client",
    ],
    "ERROR": [
        "Database connection timeout for request",
        "Failed to process payment request",
        "Unhandled exception in request handler",
        "Service unavailable for upstream request",
    ],
}


def generate_log(path, lines=24):
    random.seed(7)
    moment = datetime.datetime(2026, 12, 1, 8, 0, 0)
    levels = ["INFO", "INFO", "INFO", "WARNING", "ERROR"]
    with open(path, "w") as log:
        for _ in range(lines):
            moment += datetime.timedelta(seconds=random.randint(20, 900))
            level = random.choice(levels)
            message = random.choice(MESSAGES[level])
            log.write(f"{moment.strftime('%Y-%m-%d %H:%M:%S')} [{level}] {message}\n")


def analyze(path):
    total_lines = total_words = total_chars = 0
    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_counter = Counter()
    with open(path, "r") as log:
        for line in log:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)
            start = line.find("[")
            end = line.find("]")
            level = line[start + 1:end]
            if level in severity:
                severity[level] += 1
            message = line[end + 1:]
            for token in message.split():
                token = token.strip(".,:;()").lower()
                if token.isalpha():
                    word_counter[token] += 1
    return total_lines, total_words, total_chars, severity, word_counter.most_common(5)


generate_log(LOG_FILE)
lines, words, chars, severity, top_words = analyze(LOG_FILE)

with open(REPORT_FILE, "w") as report:
    report.write("=" * 45 + "\n")
    report.write("          SERVER LOG ANALYSIS REPORT\n")
    report.write("=" * 45 + "\n")
    report.write(f"Source file      : server.log\n")
    report.write(f"Total lines      : {lines}\n")
    report.write(f"Total words      : {words}\n")
    report.write(f"Total characters : {chars}\n\n")
    report.write("Severity counts\n")
    for level, count in severity.items():
        report.write(f"  {level:<8}: {count}\n")
    report.write("\nTop 5 most frequent words (log messages)\n")
    for rank, (word, count) in enumerate(top_words, start=1):
        report.write(f"  {rank}. {word:<15} {count}\n")

with open(AUDIT_FILE, "a") as audit:
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    audit.write(f"{stamp} - Log analysis executed on server.log ({lines} lines analysed)\n")

with open(REPORT_FILE, "r") as report:
    print(report.read())
print("Files generated: server.log, report.txt, audit.txt")
