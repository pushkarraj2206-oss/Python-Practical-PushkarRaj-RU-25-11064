# Python Programming Practical - GitHub Submission

**Name:** Pushkar Raj
**Roll Number (ERP):** RU-25-11064
**Email:** pushkar.raj@rungta.org

## Questions Attempted

| Unit | Questions Attempted | Programs |
|------|---------------------|----------|
| Unit 1 | 1.2, 1.3 | Text Forensics & Password Policy Auditor; Immutable Student Gradebook Analytics |
| Unit 2 | 2.2, 2.3 | Functional Data Pipeline & Recursive Toolkit; Fault-Tolerant Scientific Calculator & Logger |
| Unit 3 | 3.1, 3.2 | Multi-Account Banking Application; University Employee & Payroll System |
| Unit 4 | 4.1, 4.2 | Multi-File Log Analyzer & Report Generator; Structured Data ETL Pipeline (CSV to JSON & XML) |
| Unit 5 | 5.2, 5.3 | Multi-Chart Student Performance Report; Executive Business Analytics Dashboard |

## Repository Structure

```
Python-Practical-PushkarRaj-RU-25-11064/
├── README.md
├── .gitignore
├── Unit_1/   q1_2_..., q1_3_...            + Output/q1_2_output.txt, q1_3_output.txt
├── Unit_2/   q2_2_..., q2_3_...            + Output/q2_2_output.txt, q2_3_output.txt
├── Unit_3/   q3_1_..., q3_2_...            + Output/q3_1_output.txt, q3_2_output.txt
├── Unit_4/   q4_1_..., q4_2_...            + Output/q4_1_output.txt, q4_2_output.txt
│             + server.log, report.txt, audit.txt, students.csv,
│               students_cleaned.json, students_cleaned.xml, students_report.html
└── Unit_5/   q5_2_..., q5_3_...            + Output/q5_2_output.txt, q5_3_output.txt
              + student_marks.csv, business_data.csv, bar_chart_subject_averages.png,
                pie_chart_grade_distribution.png, histogram_percentages.png, dashboard.png
```

## Output of Each Practical

Every program has a saved console output in the `Output/` folder of its unit
(interactive programs show the sample inputs typed in). Graph programs (Unit 5) also
save their charts as `.png` files in the unit folder.

## Requirements

Python 3.9+ with `numpy`, `pandas` and `matplotlib` (`pip install numpy pandas matplotlib`).
Units 1 to 3 use only the standard library.

## Running

Run any file from inside its unit folder, for example:

```
cd Unit_4
python q4_1_log_analyzer_report_generator.py
```

Generated files (`.txt`, `.csv`, `.json`, `.xml`, `.html`, `.png`) are saved in the same unit folder.
