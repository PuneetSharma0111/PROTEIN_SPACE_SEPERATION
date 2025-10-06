import os
import subprocess
import sys

# ─────────────────────────────
# STEP 1–5: Create folder structure
# ─────────────────────────────
base_dir = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA"
structure = {
    "ACTIVE_DOCKING_RESULTS": [
        "ACTIVE_Docking_Results",
        "ACTIVE_SPLIT_BASED_OF_ENERGY_.75",
        "Energy_ACTIVE"
    ],
    "Protein_PREprocessig": [
        "CONFIGURE_FILE",
        "PROTEIN_PREPROCESSING"
    ],
    "PLIP_COMPLEX_ML": [
        "ACTIVE_PDB_to_SMILE",
        "PLIP_ACTIVE_MOVE",
        "PLIP_ACTIVE_COMPLEX_ML",
        "PubCHEM_ML_ACTIVE"
    ],
    "LIGAND_PREPROCESSING": [
        "LIGAND_NAME",
        "LIGAND_PREPROCESSING"
    ],
    "FIND": [],
    "PYMOLE_BASED_PROTEIN_LIGAND": [],
}

try:
    os.makedirs(base_dir, exist_ok=True)
    for folder, subfolders in structure.items():
        parent = os.path.join(base_dir, folder)
        os.makedirs(parent, exist_ok=True)
        for sub in subfolders:
            os.makedirs(os.path.join(parent, sub), exist_ok=True)
    print("[STEP 1 to 5 COMPLETED] Folder structure created.")
except Exception as e:
    print(f"[ERROR] Folder structure creation failed: {e}")
    sys.exit(1)

# ─────────────────────────────
# STEP 6–21: Scripts to run
# ─────────────────────────────
scripts = [
    "ligand_pdbqt_Postive.py",
    "File_copy_Protein_config.py",
    "Protein_Preprocessing.py",
    "generate_grid.py",
    "Data_put_config.py",
    "vina_screening_Active.py",
    "SPLIT_ACTIVE.py",
    "Energy_Each_ACTIVE_file.py",                 # STEP 19
    "ENERGY_REMOVE_ACTIVE_NAME.py",               # STEP 21
    "PYMOLE_ACTIVE_PROTEIN_LIGAND.py",
    "PLIP_COMPLEX_ML_ACTIVE.py",
    "PLIP_ACTIVE_MOVE.py",
    "PDB_SMILE_ACTIVE.py",
    "PubCHEM_ML_ACTIVE.py",
    "REMOVE_EXTRA_NAME_ACTIVE.py",
    "ADD_ACTIVE_COLUMNS_ENEGY.py",                # STEP 36
    "MOVE_MODEL.py",
    "move_file.py",
    "Feature_seperation.py"
]

automation_script_path = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_SCRIPT"

# Run scripts one-by-one
for idx, script in enumerate(scripts, start=6):
    script_path = os.path.join(automation_script_path, script)
    print(f"[RUNNING STEP {idx}] Executing: {script_path}")
    if not os.path.exists(script_path):
        print(f"[ERROR] Step {idx} failed: {script_path}\nFile not found.")
        print(f"[ABORTED] Automation stopped at STEP {idx}")
        sys.exit(1)
    try:
        subprocess.run(["python3", script_path], check=True)
    except subprocess.CalledProcessError:
        print(f"[ERROR] Step {idx} failed: {script_path}")
        print(f"[ABORTED] Automation stopped at STEP {idx}")
        sys.exit(1)

print("\n✅ All steps completed successfully.")

