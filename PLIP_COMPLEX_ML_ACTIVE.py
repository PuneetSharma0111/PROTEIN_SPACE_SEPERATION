import os
import glob
import subprocess

# === Define input/output directories ===
INPUT_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PYMOLE_BASED_PROTEIN_LIGAND"
OUTPUT_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PLIP_ACTIVE_COMPLEX_ML"

# === Ensure output directory exists ===
os.makedirs(OUTPUT_DIR, exist_ok=True)

# === Find all PDB files in the input directory ===
pdb_files = glob.glob(os.path.join(INPUT_DIR, "*.pdb"))

# === Run PLIP on each file ===
for pdb_file in pdb_files:
    base_name = os.path.splitext(os.path.basename(pdb_file))[0]
    output_path = os.path.join(OUTPUT_DIR, base_name)

    # Build PLIP command
    cmd = ["plip", "-f", pdb_file, "-o", output_path]

    try:
        subprocess.run(cmd, check=True)
        print(f"✅ Processed {base_name}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error processing {base_name}: {e}")

