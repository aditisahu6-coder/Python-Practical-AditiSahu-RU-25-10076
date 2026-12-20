# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    "Student": [
        "Aditi", "Rahul", "Priya", "Aman", "Neha",
        "Ravi", "Simran", "Karan", "Meera", "Arjun",
        "Pooja", "Vikas", "Anjali", "Rohan", "Sneha",
        "Varun", "Isha", "Kabir", "Diya", "Aryan"
    ],
    "Python": [85, 72, 90, 45, 88, 67, 55, 39, 95, 78,
               82, 61, 74, 91, 69, 80, 93, 58, 87, 76],
    "DSA": [78, 68, 92, 42, 85, 70, 60, 35, 96, 75,
            80, 64, 72, 89, 71, 83, 90, 56, 88, 79],
    "Mathematics": [90, 75, 88, 50, 92, 65, 58, 40, 94, 80,
                    85, 67, 77, 93, 70, 82, 91, 62, 89, 78],
    "AI_ML": [88, 70, 95, 48, 86, 72, 62, 38, 98, 82,
              84, 66, 79, 90, 73, 85, 94, 60, 91, 80],
    "English": [82, 80, 85, 55, 90, 75, 68, 45, 92, 84,
                88, 70, 81, 87, 76, 86, 95, 65, 90, 83]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ["Python", "DSA", "Mathematics", "AI_ML", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("--- STUDENT PERFORMANCE REPORT ---")
print(df)

# Subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# Chart 1: Bar Chart
plt.figure(figsize=(9, 6))

bars = plt.bar(subjects, averages)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

# Chart 2: Pie Chart
grade_counts = df["Grade"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(grade_counts) - 1),
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Histogram
plt.figure(figsize=(8, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black"
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nAll three charts saved successfully!")
print("1. subject_averages.png")
print("2. grade_distribution.png")
print("3. percentage_histogram.png")
