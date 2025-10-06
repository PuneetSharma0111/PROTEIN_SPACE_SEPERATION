import os
import glob
import subprocess

# === Fixed paths ===
RECEPTOR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING/new_protein.pdbqt"
LIGAND_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/ACTIVE_SPLIT_BASED_OF_ENERGY_.75"
OUTPUT_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PYMOLE_BASED_PROTEIN_LIGAND"
PYMOL_EXEC = "/home/vishal/A_HIOT_NEW/NEW_Feature_try/new_feature_MD_GROMACS/try_gromacs/check_ligand_protein/pymol/bin/pymol"

# === Ensure output directory exists ===
os.makedirs(OUTPUT_DIR, exist_ok=True)

# === Process each ligand ===
ligand_files = glob.glob(os.path.join(LIGAND_DIR, "*.pdbqt"))

for ligand in ligand_files:
    ligand_name = os.path.basename(ligand).replace(".pdbqt", "")
    output_file = os.path.join(OUTPUT_DIR, f"complex_3odu_{ligand_name}.pdb")
    pymol_script = f"save_complex_{ligand_name}.pml"

    # Write PyMOL script
    with open(pymol_script, 'w') as f:
        f.write(f"load {RECEPTOR}, receptor\n")
        f.write(f"load {ligand}, ligand\n")
        f.write("create complex, receptor or ligand\n")
        f.write(f"save {output_file}, complex\n")
        f.write("quit\n")

    # Run PyMOL in quiet mode with the script
    subprocess.run([PYMOL_EXEC, "-cq", pymol_script], check=True)

    # Remove temporary PyMOL script
    os.remove(pymol_script)

    print(f"✅ Saved complex: {output_file}")

