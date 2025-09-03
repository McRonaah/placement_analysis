import pandas as pd

# Load dataset
df = pd.read_excel("placement_dataset_500.xlsx")

# Preview first 10 rows
print("\n--- First 10 Rows ---")
print(df.head(10))

# List columns
print("\n--- Columns ---")
print(df.columns.tolist())

# Dataset info
print("\n--- Info ---")
print(df.info())

# Missing values
print("\n--- Missing Values ---")
print(df.isna().sum())


# Overall placement rates
placement_rate = df['Placement_Status'].value_counts(normalize=True) * 100
print("\n--- Placement Rate (%) ---")
print(placement_rate)

# Number placed vs not placed
placement_counts = df['Placement_Status'].value_counts()
print("\n--- Placement Counts ---")
print(placement_counts)

# Industry distribution (only for placed students)
industry_dist = df[df['Placement_Status']=="Placed"]['Industry'].value_counts(normalize=True) * 100
print("\n--- Industry Distribution (%) ---")
print(industry_dist)

# Salary trends
salary_stats = df[df['Placement_Status']=="Placed"]['Salary (Ksh)'].describe()
print("\n--- Salary Statistics ---")
print(salary_stats)


# Location distribution (only for placed students)
location_dist = df[df['Placement_Status']=="Placed"]['Location'].value_counts(normalize=True) * 100
print("\n--- Location Distribution (%) ---")
print(location_dist)

# Time to placement analysis (only for placed students)
time_stats = df[df['Placement_Status']=="Placed"]['Time_to_Placement_Days'].describe()
print("\n--- Time to Placement (days) ---")
print(time_stats)

# Performance by program
program_perf = df.groupby('Program')['Placement_Status'].value_counts(normalize=True).unstack().fillna(0) * 100
print("\n--- Program Performance (%) ---")
print(program_perf)

# Top employers by number of hires (only for placed students)
top_employers = df['Employer'].value_counts().head(10)
print("\n--- Top 10 Employers by Hires ---")
print(top_employers)