import pandas as pd
import matplotlib.pyplot as plt

# Read the billing CSV file.
df = pd.read_csv("billing_oct2026.csv", parse_dates=["date"])

# Replace blank project tags with a clear label.
df["tag_project"] = df["tag_project"].fillna("").replace("", "UNTAGGED")

# Calculate total monthly spend.
total = df["cost_inr"].sum()
print(f"Total October spend: Rs {total:,.2f}")

# Calculate spending by project.
by_project = (
    df.groupby("tag_project")["cost_inr"]
    .sum()
    .sort_values(ascending=False)
)
print("\\nSpend by project:")
print(by_project.round(2))

# Create a project-versus-service pivot table.
pivot = df.pivot_table(
    index="tag_project",
    columns="service",
    values="cost_inr",
    aggfunc="sum",
    margins=True,
    margins_name="Total",
).round(2)

print("\\nProject x Service:")
print(pivot)

# Save the pivot table as a CSV report.
pivot.to_csv("cost_report_oct2026.csv")

# Calculate the amount and percentage of untagged spending.
untagged = by_project.get("UNTAGGED", 0)
percentage = (untagged / total * 100) if total else 0
print(f"\\nUntagged spend: Rs {untagged:,.2f} ({percentage:.1f}% of total)")

# Save a bar chart showing cost by project.
by_project.plot(kind="bar", title="October 2026 cost by project (INR)")
plt.xlabel("Project")
plt.ylabel("Cost (INR)")
plt.tight_layout()
plt.savefig("cost_by_project.png", dpi=120)
plt.close()

# Save a line chart showing daily spending.
df.groupby("date")["cost_inr"].sum().plot(
    kind="line", title="Daily spend (INR)"
)
plt.xlabel("Date")
plt.ylabel("Cost (INR)")
plt.tight_layout()
plt.savefig("daily_spend.png", dpi=120)
plt.close()

print("\\nReports created:")
print("- cost_report_oct2026.csv")
print("- cost_by_project.png")
print("- daily_spend.png")
