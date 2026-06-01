import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("🚀 STARTING AUTOMATED WORKFORCE OPTIMIZATION PIPELINE...\n")

# 1. Ingest Data Stream
if not os.path.exists('data/raw/workforce_data.csv'):
    raise FileNotFoundError("Missing raw data stream. Please run data_generator.py first.")

df = pd.read_csv('data/raw/workforce_data.csv')
print("📥 Step 1: Corporate records successfully ingested.")

# 2. Algorithmic Feature Engineering
df['high_friction'] = ((df['average_monthly_hours'] > 220) & (df['monthly_salary'] < 5000)).astype(int)
print("⚙️  Step 2: Multi-variable friction flags engineered.")

# 3. Automated Logging & Analytics Auditing
print("\n🔍 Step 3: Generating Departmental Workload Audit...")
dept_hours = df.groupby('department')['average_monthly_hours'].mean()
for dept, avg_hours in dept_hours.items():
    if avg_hours > 200:
        print(f"   🚨 ALERT! {dept} department crosses overtime safety limits ({avg_hours:.2f} hrs/mo).")
    else:
        print(f"   ✅ Normal: {dept} department within limits ({avg_hours:.2f} hrs/mo).")

# 4. Create and Save the Executive Dashboard File
print("\n🎨 Step 4: Generating visual reporting dashboard...")
fig, axes = plt.subplots(1, 2, figsize=(15, 6))
fig.suptitle('Workforce Attrition & Friction Analysis Dashboard', fontsize=16, fontweight='bold')

sns.barplot(ax=axes[0], x='department', y='attrition', hue='department', data=df, errorbar=None, palette='viridis', legend=False)
axes[0].set_title('Turnover Rate by Department')
axes[0].set_ylabel('Proportion of Employees Who Quit')

sns.barplot(ax=axes[1], x='high_friction', y='attrition', hue='high_friction', data=df, errorbar=None, palette='Reds', legend=False)
axes[1].set_title('Turnover Rate: Normal vs High Friction Zone')
axes[1].set_xticks([0, 1])
axes[1].set_xticklabels(['Normal Zone', 'High Friction Zone'])
axes[1].set_ylabel('Proportion of Employees Who Quit')

plt.tight_layout()

# Save the dashboard out as a standalone reporting file
os.makedirs('reports', exist_ok=True)
report_path = 'reports/workforce_attrition_dashboard.png'
plt.savefig(report_path, dpi=300)
plt.close()

print(f"\n💾 Step 5: Export complete! Standalone executive visual report saved safely to: '{report_path}'")
print("\n🏁 PIPELINE EXECUTION COMPLETE. READY FOR DEPLOYMENT.")