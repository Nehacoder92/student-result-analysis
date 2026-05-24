import pandas as pd
import matplotlib.pyplot as plt

# Create data directly
data = {
    "Name": ["Rahul", "Neha", "Aman", "Priya", "Rohit"],
    "Math": [85, 92, 70, 95, 60],
    "Science": [78, 88, 75, 90, 65],
    "English": [90, 95, 80, 93, 70]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print(df)

# Calculate total
df["Total"] = df["Math"] + df["Science"] + df["English"]

# Average
df["Average"] = df["Total"] / 3

# Topper
topper = df[df["Total"] == df["Total"].max()]

print("\nTopper Details:")
print(topper)

# Graph
plt.bar(df["Name"], df["Total"])

plt.title("Student Total Marks")
plt.xlabel("Students")
plt.ylabel("Total Marks")

plt.show()

print("\nAnalysis Completed Successfully!")