import pandas as pd

# File paths
decoys_csv = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PubCHEM_ML_ACTIVE/PubCHEM_CHEMICAL_1_ACTIVE.csv"
energy_csv = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/Energy_ACTIVE/ENERGY_REMOVE_ACTIVE_NAME.csv"
output_csv = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/PubCHEM_CHEMICAL_1_ACTIVE_with_energy.csv"

# Read the decoy descriptors file
decoys_df = pd.read_csv(decoys_csv)

# Read the energy file (treating .py as CSV, no header)
energy_df = pd.read_csv(energy_csv, names=["Name", "energy"], engine="python")

# Strip whitespace to ensure clean matching
decoys_df["Name"] = decoys_df["Name"].str.strip()
energy_df["Name"] = energy_df["Name"].str.strip()

# Merge on 'Name'
merged_df = pd.merge(decoys_df, energy_df, on="Name", how="left")

# Save the updated DataFrame
merged_df.to_csv(output_csv, index=False)

print("✅ Energy column added successfully.")
print(f"📄 Output saved to: {output_csv}")

