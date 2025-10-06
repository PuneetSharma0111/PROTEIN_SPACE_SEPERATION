import os
import re
import pandas as pd

# Path to folder containing .pdbqt files
input_folder = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/ACTIVE_SPLIT_BASED_OF_ENERGY_.75"
output_csv = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/Energy_ACTIVE/Extracted_Active_energies.csv"

data = []

# Loop through all .pdbqt files in the folder
for filename in os.listdir(input_folder):
    if filename.endswith(".pdbqt"):
        filepath = os.path.join(input_folder, filename)
        with open(filepath, 'r') as file:
            for line in file:
                if line.strip().startswith("REMARK VINA RESULT:"):
                    match = re.search(r"REMARK VINA RESULT:\s*(-?\d+\.\d+)", line)
                    if match:
                        energy = float(match.group(1))
                        data.append({"Name": filename, "Energy": energy})
                    break  # Only the first matching line is needed

# Convert to DataFrame and export
df = pd.DataFrame(data)
df.to_csv(output_csv, index=False)

print(f"✅ Extracted energies saved to: {output_csv}")

