# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 5 | Question: 5.2

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
GRADE_COLORS = {"A": "#2e7d32", "B": "#1e88e5", "C": "#fb8c00", "D": "#8e24aa", "F": "#e53935"}
SUBJECT_COLORS = ["#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#e53935"]

rng = np.random.default_rng(21)
ability = rng.normal(64, 19, size=(24, 1))
marks = np.clip((ability + rng.normal(0, 8, size=(24, 5))).round(), 10, 100).astype(int)
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student {i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 60, 75, 90, 100.01],
                     labels=["F", "D", "C", "B", "A"], right=False).astype(str)

subject_averages = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(GRADE_ORDER).dropna().astype(int)

df.to_csv(os.path.join(BASE_DIR, "student_marks.csv"), index=False)

print("Student performance data (first 8 rows):")
print(df.head(8).to_string(index=False))
print("\nSubject averages:\n", subject_averages.to_string())
print("\nGrade distribution:\n", grade_counts.to_string())

plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(subject_averages.index, subject_averages.values, color=SUBJECT_COLORS, edgecolor="black")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8, f"{bar.get_height():.1f}",
            ha="center", va="bottom", fontsize=11, fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=15, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(handles=[Patch(facecolor=c, edgecolor="black", label=s) for c, s in zip(SUBJECT_COLORS, SUBJECTS)],
          title="Subjects", loc="upper right")
fig.tight_layout()
fig.savefig(os.path.join(BASE_DIR, "bar_chart_subject_averages.png"), dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 8))
top_index = int(np.argmax(grade_counts.values))
explode = [0.12 if i == top_index else 0 for i in range(len(grade_counts))]
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, explode=explode,
    colors=[GRADE_COLORS[g] for g in grade_counts.index], autopct="%1.1f%%",
    startangle=90, shadow=True, wedgeprops={"edgecolor": "white"})
for text in autotexts:
    text.set_color("white")
    text.set_fontweight("bold")
ax.set_title("Grade Distribution (%)", fontsize=15, fontweight="bold")
ax.legend(wedges, [f"Grade {g} ({c})" for g, c in grade_counts.items()], title="Grades",
          loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig(os.path.join(BASE_DIR, "pie_chart_grade_distribution.png"), dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df["Percentage"], bins=8, color="#1e88e5", edgecolor="black", alpha=0.85, label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", linewidth=2,
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE_DIR, "histogram_percentages.png"), dpi=300)
plt.close(fig)

print("\nFiles generated: student_marks.csv, bar_chart_subject_averages.png, "
      "pie_chart_grade_distribution.png, histogram_percentages.png")
