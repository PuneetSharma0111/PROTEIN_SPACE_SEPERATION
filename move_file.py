import shutil
import os

# Define source and destination paths
source_path = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Protein_configure/kelkoth_train_top_20_vars.csv"          # Update with actual file path
destination_folder = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND"      # Update with actual destination folder

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Build destination path
destination_path = os.path.join(destination_folder, os.path.basename(source_path))

# Move the file
shutil.copy(source_path, destination_path)

print(f"File moved to: {destination_path}")

