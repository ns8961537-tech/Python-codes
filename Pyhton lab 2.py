import pandas as pd
n = int(input())
records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append([name, marks, attendance])

df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])
df["Marks"] = pd.to_numeric(df["Marks"])
df["Attendance"] = pd.to_numeric(df["Attendance"])

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    eligible = eligible.sort_values(
        by=["Marks", "Name"], ascending=[False, True]
    )
    print(eligible.to_string(index=False))
    print("Total eligible:", len(eligible))