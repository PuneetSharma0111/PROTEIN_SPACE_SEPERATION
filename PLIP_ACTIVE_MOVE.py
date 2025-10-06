import os
import shutil
import glob

# === Set your paths here ===
SOURCE_ROOT = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PLIP_ACTIVE_COMPLEX_ML"
DEST_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PLIP_ACTIVE_MOVE"

# === Ensure destination exists ===
os.makedirs(DEST_DIR, exist_ok=True)

# === Process each folder ===
for folder_name in os.listdir(SOURCE_ROOT):
    folder_path = os.path.join(SOURCE_ROOT, folder_name)
    if not os.path.isdir(folder_path):
        continue

    # Look for file matching pattern
    pattern = os.path.join(folder_path, "plipfixed.complex_*.pdb")
    matching_files = glob.glob(pattern)

    if matching_files:
        source_file = matching_files[0]  # pick the first match
        dest_file = os.path.join(DEST_DIR, os.path.basename(source_file))
        shutil.copy(source_file, dest_file)  # ✅ changed from move() to copy()
        print(f"✅ Copied: {os.path.basename(source_file)}")
    else:
        print(f"⚠️ No matching plipfixed file found in: {folder_name}")

