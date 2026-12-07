import pandas as pd

n = int(input())
records = []

for _ in range(n):
    name, m1, m2, m3, attendance = input().split()
    records.append({
        "Name": name,
        "Subject1": int(m1),
        "Subject2": int(m2),
        "Subject3": int(m3),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)
subject_columns = ["Subject1", "Subject2", "Subject3"]
df["Average"] = df[subject_columns].mean(axis=1)

passed = (
    (df["Subject1"] >= 40) &
    (df["Subject2"] >= 40) &
    (df["Subject3"] >= 40) &
    (df["Attendance"] >= 75)
)
df["Result"] = passed.map({True: "Pass", False: "Fail"})

class_average = df["Average"].mean()
top_student = df.loc[df["Average"].idxmax(), "Name"]
pass_count = int(passed.sum())
fail_names = df.loc[~passed, "Name"].tolist()

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {top_student}")
print("Number of Students Passed:", pass_count)
print("Failed Students:", ", ".join(fail_names) if fail_names else "None")

df.to_csv("student_report.csv", index=False)
print("File saved: student_report.csv")
