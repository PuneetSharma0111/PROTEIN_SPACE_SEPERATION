#!/usr/bin/env python3
"""
run_prepare_receptor.py

Equivalent to:
  /path/to/pythonsh /path/to/prepare_receptor4.py \
    -r 3odu.pdb -o new_protein.pdbqt \
    -A checkhydrogens -U nphs_lps_waters
"""

import subprocess
from pathlib import Path

# ──────────────── CONFIGURATION ────────────────
PYTHONSH_PATH = "/home/vishal/A_HIOT_NEW/NEW_Feature_try/new_feature_MD_GROMACS/try_gromacs/check_ligand_protein/mgltools_x86_64Linux2_1.5.7/bin/pythonsh"

SCRIPT_PATH  = "/home/vishal/A_HIOT_NEW/NEW_Feature_try/new_feature_MD_GROMACS/try_gromacs/check_ligand_protein/mgltools_x86_64Linux2_1.5.7/MGLToolsPckgs/AutoDockTools/Utilities24/prepare_receptor4.py"

INPUT_PDB    = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING/8ygw.pdb"
OUTPUT_PDBQT = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING/new_protein.pdbqt"

ADD_HYDROGENS = "checkhydrogens"
REMOVE_GROUPS = "nphs_lps_waters"
# ───────────────────────────────────────────────

# Build the command
cmd = [
    PYTHONSH_PATH,
    SCRIPT_PATH,
    "-r", INPUT_PDB,
    "-o", OUTPUT_PDBQT,
    "-A", ADD_HYDROGENS,
    "-U", REMOVE_GROUPS,
]

# Run the command
print("▶ Running prepare_receptor4.py with:")
print(" ", " \\\n   ".join(cmd))

result = subprocess.run(cmd, capture_output=True, text=True)

# Output results
if result.returncode == 0:
    print("✅ Receptor prepared successfully.")
else:
    print("❌ Failed to prepare receptor.")
    print("Error output:\n", result.stderr)

