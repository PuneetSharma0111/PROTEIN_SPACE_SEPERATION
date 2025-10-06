import os
import shutil

# Source directory where both files are located
source_dir = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Protein_configure"

# Filenames to copy
file1 = "config.txt"
file2 = "8ygw.pdb"

# Destination paths
destination1 = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/CONFIGURE_FILE"
destination2 = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING"

# Create destination folders if they don't exist
os.makedirs(destination1, exist_ok=True)
os.makedirs(destination2, exist_ok=True)

# Define full source paths
source_path1 = os.path.join(source_dir, file1)
source_path2 = os.path.join(source_dir, file2)

# Define destination paths
dest_path1 = os.path.join(destination1, file1)
dest_path2 = os.path.join(destination2, file2)

# Copy files
try:
    shutil.copy(source_path1, dest_path1)
    print(f"✅ Copied {file1} to {destination1}")
except Exception as e:
    print(f"❌ Error copying {file1}: {e}")

try:
    shutil.copy(source_path2, dest_path2)
    print(f"✅ Copied {file2} to {destination2}")
except Exception as e:
    print(f"❌ Error copying {file2}: {e}")

