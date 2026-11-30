from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

smoking = pd.read_csv(ROOT / "data" / "smoking_rates.csv")
cancer = pd.read_csv(ROOT / "data" / "lung_cancer_cases.csv")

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

plt.figure(figsize=(8, 5))
plt.plot(cancer.year, cancer.new_cases, marker="o")
plt.title("New Lung Cancer Cases in Korea")
plt.xlabel("Year")
plt.ylabel("New cases")
plt.grid(True, alpha=.3)
plt.tight_layout()
plt.savefig(OUT / "lung_cancer_cases.png", dpi=180)
plt.close()

print("Charts saved in outputs/")
