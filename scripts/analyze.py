from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

smoking = pd.read_csv(ROOT / "data" / "smoking_rates.csv")
cancer = pd.read_csv(ROOT / "data" / "lung_cancer_cases.csv")

# Smoking prevalence by sex
plt.figure(figsize=(9, 5))
for col, label in [("total_percent", "Overall"), ("male_percent", "Male"), ("female_percent", "Female")]:
    plt.plot(smoking.year, smoking[col], marker="o", label=label)
plt.title("Adult Smoking Prevalence in Korea")
plt.xlabel("Year")
plt.ylabel("Prevalence (%)")
plt.grid(True, alpha=.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "smoking_trends.png", dpi=180)
plt.close()

# Lung cancer case counts (not incidence rates)
plt.figure(figsize=(8, 5))
plt.plot(cancer.year, cancer.new_cases, marker="o")
plt.title("New Lung Cancer Cases in Korea")
plt.xlabel("Year")
plt.ylabel("New cases")
plt.grid(True, alpha=.3)
plt.tight_layout()
plt.savefig(OUT / "lung_cancer_cases.png", dpi=180)
plt.close()

# Relative trend comparison during overlapping years; index first common year = 100.
merged = pd.merge(smoking[["year", "total_percent"]], cancer[["year", "new_cases"]], on="year")
if not merged.empty:
    merged = merged.sort_values("year")
    merged["smoking_index"] = merged["total_percent"] / merged["total_percent"].iloc[0] * 100
    merged["cancer_cases_index"] = merged["new_cases"] / merged["new_cases"].iloc[0] * 100
    merged.to_csv(OUT / "comparison_data.csv", index=False)
    plt.figure(figsize=(9, 5))
    plt.plot(merged.year, merged.smoking_index, marker="o", label="Smoking prevalence index")
    plt.plot(merged.year, merged.cancer_cases_index, marker="o", label="Lung cancer case index")
    plt.axhline(100, linestyle="--", linewidth=1)
    plt.title("Relative Trends: Smoking Prevalence and Lung Cancer Cases")
    plt.xlabel("Year")
    plt.ylabel("Index (first common year = 100)")
    plt.grid(True, alpha=.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "relative_trends_comparison.png", dpi=180)
    plt.close()

print("Charts and comparison data saved in outputs/")
