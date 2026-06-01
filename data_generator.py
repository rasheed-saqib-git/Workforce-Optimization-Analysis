import pandas as pd
import numpy as np
import os

# Set random seed for consistency
np.random.seed(42)
n_employees = 1000

# Manufacture a corporate ecosystem
data = {
    'employee_id': [f"EMP_{i:04d}" for i in range(1, n_employees + 1)],
    'department': np.random.choice(['Sales', 'Engineering', 'Marketing', 'HR', 'Finance'], n_employees, p=[0.3, 0.35, 0.15, 0.08, 0.12]),
    'monthly_salary': np.random.randint(3500, 15000, n_employees),
    'years_at_company': np.random.randint(1, 11, n_employees),
    'average_monthly_hours': np.random.randint(140, 260, n_employees),
    'performance_rating': np.random.choice([1, 2, 3, 4], n_employees, p=[0.1, 0.2, 0.5, 0.2]),
}

df = pd.DataFrame(data)

# Inject logical workforce attrition patterns (Friction Points)
attrition_prob = []
for index, row in df.iterrows():
    prob = 0.05
    if row['average_monthly_hours'] > 220: prob += 0.35  # Overworked
    if row['monthly_salary'] < 5000: prob += 0.25         # Underpaid
    if row['performance_rating'] == 1: prob += 0.20       # Unengaged
    attrition_prob.append(min(prob, 0.95))

df['attrition'] = np.random.binomial(1, attrition_prob)

# Create raw data directory structural tree
os.makedirs('data/raw', exist_ok=True)
df.to_csv('data/raw/workforce_data.csv', index=False)
print("✅ Success! Raw corporate workforce data stream successfully manufactured inside 'data/raw/'.")
