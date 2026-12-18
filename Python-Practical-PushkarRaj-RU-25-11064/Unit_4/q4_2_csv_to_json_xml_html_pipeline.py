# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 4 | Question: 4.2

import os
import csv
import json
import html
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
JSON_FILE = os.path.join(BASE_DIR, "students_cleaned.json")
XML_FILE = os.path.join(BASE_DIR, "students_cleaned.xml")
HTML_FILE = os.path.join(BASE_DIR, "students_report.html")
THRESHOLD = 60

RECORDS = [
    (1, "Aarav Sharma", "CSE", 82, "Pass"),
    (2, "Diya Verma", "CSE", 91, "Pass"),
    (3, "Rohan Mehta", "ECE", 58, "Pass"),
    (4, "Sneha Iyer", "ECE", 67, "Pass"),
    (5, "Kabir Singh", "ME", 45, "Pass"),
    (6, "Ishita Das", "ME", 73, "Pass"),
    (7, "Vivaan Patel", "CSE", 38, "Fail"),
    (8, "Anika Joshi", "CIVIL", 88, "Pass"),
    (9, "Arjun Nair", "CIVIL", 62, "Pass"),
    (10, "Meera Reddy", "ECE", 35, "Fail"),
    (11, "Yash Gupta", "ME", 79, "Pass"),
    (12, "Tanvi Rao", "CSE", 94, "Pass"),
]

with open(CSV_FILE, "w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(RECORDS)

with open(CSV_FILE, "r", newline="") as handle:
    rows = list(csv.DictReader(handle))
for row in rows:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in rows]
overall = {
    "count": len(rows),
    "mean": round(sum(scores) / len(scores), 2),
    "min": min(scores),
    "max": max(scores),
}

groups = {}
for row in rows:
    groups.setdefault(row["Branch"], []).append(row["Score"])
group_stats = {
    branch: {
        "count": len(values),
        "mean": round(sum(values) / len(values), 2),
        "min": min(values),
        "max": max(values),
    }
    for branch, values in groups.items()
}

filtered = [row for row in rows if row["Score"] >= THRESHOLD and row["Status"] == "Pass"]

print("Overall statistics:", overall)
print("\nBranch-wise statistics")
print(f"{'Branch':<8}{'Count':>7}{'Mean':>9}{'Min':>7}{'Max':>7}")
for branch, stat in group_stats.items():
    print(f"{branch:<8}{stat['count']:>7}{stat['mean']:>9.2f}{stat['min']:>7.0f}{stat['max']:>7.0f}")
print(f"\nRecords with Score >= {THRESHOLD} and Status = Pass: {len(filtered)}")
for row in filtered:
    print(f"  {row['ID']:>2}  {row['Name']:<15}{row['Branch']:<8}{row['Score']:.0f}")

with open(JSON_FILE, "w") as handle:
    json.dump({"threshold": THRESHOLD, "overall": overall, "branch_summary": group_stats,
               "records": filtered}, handle, indent=4)

root = ET.Element("Students", threshold=str(THRESHOLD))
summary = ET.SubElement(root, "Summary")
for key, value in overall.items():
    ET.SubElement(summary, key.capitalize()).text = str(value)
for branch, stat in group_stats.items():
    node = ET.SubElement(summary, "Branch", name=branch)
    for key, value in stat.items():
        ET.SubElement(node, key.capitalize()).text = str(value)
records_node = ET.SubElement(root, "Records")
for row in filtered:
    student = ET.SubElement(records_node, "Student", id=str(row["ID"]))
    ET.SubElement(student, "Name").text = row["Name"]
    ET.SubElement(student, "Branch").text = row["Branch"]
    ET.SubElement(student, "Score").text = str(int(row["Score"]))
    ET.SubElement(student, "Status").text = row["Status"]
tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    f"        <tr><td>{row['ID']}</td><td>{html.escape(row['Name'])}</td>"
    f"<td>{html.escape(row['Branch'])}</td><td>{row['Score']:.0f}</td>"
    f"<td>{html.escape(row['Status'])}</td></tr>"
    for row in filtered
)
html_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Student Performance Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; color: #222; }}
        h1 {{ color: #1f3a5f; }}
        table {{ border-collapse: collapse; width: 70%; background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,0.15); }}
        th {{ background: #1f3a5f; color: #fff; padding: 10px; text-align: left; }}
        td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
        tr:nth-child(even) {{ background: #f0f4fa; }}
        tr:hover {{ background: #dfe9f7; }}
        p {{ margin-top: 16px; }}
    </style>
</head>
<body>
    <h1>Student Performance Report</h1>
    <p>Students with score of {THRESHOLD} or above (Pass): {len(filtered)} of {overall['count']} |
       Mean score: {overall['mean']} | Min: {overall['min']:.0f} | Max: {overall['max']:.0f}</p>
    <table>
        <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{table_rows}
    </table>
</body>
</html>
"""
with open(HTML_FILE, "w", encoding="utf-8") as handle:
    handle.write(html_page)

print("\nFiles generated: students.csv, students_cleaned.json, students_cleaned.xml, students_report.html")
