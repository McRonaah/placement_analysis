import pandas as pd

# =========================
# 1. Load the dataset
# =========================
df = pd.read_excel("placement_dataset_500.xlsx")

print("\n--- Dataset Loaded Successfully ---")
print(f"Total rows: {len(df)}")
print(f"Columns: {df.columns.tolist()}")

# =========================
# 2. Placement Rate
# =========================
placement_counts = df['Placement_Status'].value_counts()
placement_rate = df['Placement_Status'].value_counts(normalize=True) * 100

print("\n--- Placement Counts ---")
print(placement_counts)
print("\n--- Placement Rate (%) ---")
print(placement_rate.round(2))

# =========================
# 3. Industry Distribution
# =========================
industry_dist = (
    df[df['Placement_Status'] == "Placed"]['Industry']
    .value_counts(normalize=True) * 100
)
print("\n--- Industry Distribution (%) ---")
print(industry_dist.round(2))

# =========================
# 4. Salary Statistics
# =========================
salary_stats = (
    df[df['Placement_Status'] == "Placed"]['Salary (Ksh)']
    .describe()
)
print("\n--- Salary Statistics ---")
print(salary_stats)

# =========================
# 5. Geographic Distribution
# =========================
location_dist = (
    df[df['Placement_Status'] == "Placed"]['Location']
    .value_counts(normalize=True) * 100
)
print("\n--- Geographic Distribution (%) ---")
print(location_dist.round(2))

# =========================
# 6. Time-to-Placement
# =========================
time_stats = (
    df[df['Placement_Status'] == "Placed"]['Time_to_Placement_Days']
    .describe()
)
print("\n--- Time to Placement (days) ---")
print(time_stats)

# =========================
# 7. Program Performance
# =========================
program_perf = (
    df.groupby('Program')['Placement_Status']
    .value_counts(normalize=True)
    .unstack()
    .fillna(0) * 100
)
print("\n--- Program Performance (%) ---")
print(program_perf.round(2))

# =========================
# 8. Top Employers
# =========================
top_employers = df['Employer'].value_counts().head(10)
print("\n--- Top 10 Employers by Hires ---")
print(top_employers)

print("\n✅ Analysis Done!")
