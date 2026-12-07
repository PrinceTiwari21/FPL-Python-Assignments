import pandas as pd

n = int(input())
records = []

for _ in range(n):
    category, value = input().split()
    records.append({"Category": category, "Value": value})

df = pd.DataFrame(records)
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = int(df["Value"].isna().sum())
category_means = df.groupby("Category")["Value"].transform("mean")
df["Value"] = df["Value"].fillna(category_means)

print("Missing Values Filled:", missing_count)
print("Category Averages:")
averages = df.groupby("Category")["Value"].mean().sort_index()
for category, average in averages.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)
print("File saved: cleaned_data.csv")
