
import pandas as pd
from pathlib import Path

# Project dataset folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

# Dataset 1: DataCo
dataco_path = DATASET_DIR / "DataCoSupplyChainDataset.csv"

# Dataset 2: Supplier Risk
print("Files found inside dataset folder:")

for file in DATASET_DIR.iterdir():
    print(file.name)

if not dataco_path.exists():
    raise FileNotFoundError(f"DataCo file not found: {dataco_path}")

if not supplier_files:
    raise FileNotFoundError("Supplier CSV file not found in dataset folder")

supplier_path = supplier_files[0]

# Read datasets
dataco = pd.read_csv(dataco_path, encoding="latin1")
supplier = pd.read_csv(supplier_path)

# Analysis function
def analyze_dataset(df, name):

    print("\n" + "=" * 60)
    print(f"DATASET ANALYSIS: {name}")
    print("=" * 60)

    print("\n1. Dataset Shape:")
    print(df.shape)

    print("\n2. Column Names:")
    print(df.columns.tolist())

    print("\n3. Data Types:")
    print(df.dtypes)

    print("\n4. Missing Values:")
    print(df.isnull().sum())

    print("\n5. Duplicate Records:")
    print(df.duplicated().sum())

    print("\n6. First Five Records:")
    print(df.head())

    print("\n7. Statistical Summary:")
    print(df.describe(include="all").T)


# Analyze both datasets
analyze_dataset(dataco, "DataCo Supply Chain")
analyze_dataset(supplier, "Supplier Risk Scorecard")

# Save analysis output
output_file = BASE_DIR / "reports" / "dataset_analysis.txt"

with open(output_file, "w", encoding="utf-8") as file:
    for name, df in [
        ("DataCo Supply Chain", dataco),
        ("Supplier Risk Scorecard", supplier)
    ]:
        file.write(f"\n{'=' * 60}\n{name}\n{'=' * 60}\n")
        file.write(f"\nShape: {df.shape}\n")
        file.write(f"\nColumns:\n{df.columns.tolist()}\n")
        file.write(f"\nData types:\n{df.dtypes.to_string()}\n")
        file.write(f"\nMissing values:\n{df.isnull().sum().to_string()}\n")
        file.write(f"\nDuplicates: {df.duplicated().sum()}\n")
        file.write(f"\nFirst five rows:\n{df.head().to_string()}\n")
        file.write(f"\nStatistics:\n{df.describe(include='all').to_string()}\n")

print("\nAnalysis completed successfully!")
print(f"Report saved at: {output_file}")
