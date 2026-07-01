# Import pandas
import pandas as pd

# Load the CSV dataset
df = pd.read_csv("students.csv")

# Display first 5 rows
print("Dataset:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing Marks with the average marks
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset after cleaning:")
print(df)

# Filter students with Marks greater than 80
high_scorers = df[df["Marks"] > 80]

print("\nStudents scoring more than 80:")
print(high_scorers)

# Group by Department and calculate average marks
average_marks = df.groupby("Department")["Marks"].mean()

print("\nAverage Marks by Department:")
print(average_marks)

# Overall statistics
print("\nSummary Statistics:")
print(df.describe())