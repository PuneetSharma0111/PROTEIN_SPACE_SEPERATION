import pandas as pd
import re

# Load CSV
file_path = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/Energy_ACTIVE/Extracted_Active_energies.csv"
df = pd.read_csv(file_path)

# Extract only 'molecule_XXX'
def extract_molecule_id(name):
    match = re.search(r"(molecule_\d+out_pose(?:_best_energy)?_-?\d+)", str(name))
    return match.group(0) if match else name

df['Name'] = df['Name'].apply(extract_molecule_id)

# Save the cleaned file
output_path = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/Energy_ACTIVE/ENERGY_REMOVE_ACTIVE_NAME.csv"
df.to_csv(output_path, index=False)

print(f"✅ Cleaned file saved to: {output_path}")

