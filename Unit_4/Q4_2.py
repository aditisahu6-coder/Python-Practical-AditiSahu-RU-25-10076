# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# Create CSV file
students = [
    [101, "Aditi", "CSE", 85, "Pass"],
    [102, "Rahul", "IT", 72, "Pass"],
    [103, "Priya", "CSE", 90, "Pass"],
    [104, "Aman", "IT", 45, "Fail"],
    [105, "Neha", "ECE", 88, "Pass"],
    [106, "Ravi", "CSE", 67, "Pass"],
    [107, "Simran", "ECE", 55, "Pass"],
    [108, "Karan", "IT", 39, "Fail"],
    [109, "Meera", "CSE", 95, "Pass"],
    [110, "Arjun", "ECE", 78, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Group-wise statistics
groups = defaultdict(list)

for student in records:
    groups[student["Branch"]].append(student["Score"])

print("--- GROUP STATISTICS ---")

for branch, scores in groups.items():
    print("\nBranch:", branch)
    print("Mean:", sum(scores) / len(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))
    print("Count:", len(scores))

# Filter students scoring 60 or above
filtered = [
    student for student in records
    if student["Score"] >= 60
]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML report
html = """
<html>
<head>
<title>Student Report</title>
<style>
body {font-family: Arial; background: #f2f2f2;}
table {border-collapse: collapse; width: 80%;}
th, td {border: 1px solid black; padding: 10px;}
th {background-color: lightblue;}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th>
</tr>
"""

for student in filtered:
    html += "<tr>"
    for value in student.values():
        html += f"<td>{value}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

print("\nFiltered Records:", len(filtered))
print("CSV, JSON, XML and HTML files generated successfully!")
