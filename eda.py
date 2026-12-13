
import os
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/Telco-Customer-Churn-Cleaned.csv")
os.makedirs("reports/eda", exist_ok=True)

print("Dataset loaded:", df.shape)
plt.figure(figsize=(7, 5))
df["Churn"].value_counts().plot(
    kind="bar",
    title="Customer Churn Distribution"
)
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/eda/churn_distribution.png")
plt.close()


contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

contract_churn.plot(
    kind="bar",
    figsize=(8, 5),
    title="Churn Rate by Contract Type"
)
plt.xlabel("Contract Type")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/eda/churn_by_contract.png")
plt.close()


plt.figure(figsize=(8, 5))

for status in ["Yes", "No"]:
    df[df["Churn"] == status]["tenure"].plot(
        kind="hist",
        bins=20,
        alpha=0.5,
        label=status
    )

plt.title("Customer Tenure by Churn Status")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")
plt.legend(title="Churn")
plt.tight_layout()
plt.savefig("reports/eda/churn_by_tenure.png")
plt.close()


plt.figure(figsize=(7, 5))

df.boxplot(
    column="MonthlyCharges",
    by="Churn"
)

plt.title("Monthly Charges by Churn Status")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.savefig("reports/eda/churn_by_monthly_charges.png")
plt.close()


internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

internet_churn.plot(
    kind="bar",
    figsize=(8, 5),
    title="Churn Rate by Internet Service"
)

plt.xlabel("Internet Service")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/eda/churn_by_internet_service.png")
plt.close()

print("\nEDA completed successfully!")
print("Five graphs saved in reports/eda/")
print("\nContract Churn Analysis:")
print(contract_churn.round(2))
print("\nInternet Service Churn Analysis:")
print(internet_churn.round(2))
