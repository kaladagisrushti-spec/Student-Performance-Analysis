import pandas as pd

data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Marks": [85, 70, 90, 60, 75],
    "Attendance": [90, 80, 95, 65, 85]
}

df = pd.DataFrame(data)

print(df)
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Analysis completed successfully!")
