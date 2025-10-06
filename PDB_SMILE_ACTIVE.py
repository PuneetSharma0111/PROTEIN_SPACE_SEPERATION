#!/usr/bin/env python3
"""
pdb_to_smiles.py
----------------
Convert every .pdb structure in INPUT_DIR to a .smi file (SMILES)
using Open Babel.  Results are written to OUTPUT_DIR, which is created
automatically if it doesn’t exist.

Equivalent Bash logic:

    mkdir -p "$OUTPUT_DIR"
    for FILE in "$INPUT_DIR"/*.pdb; do
        BASENAME=$(basename "$FILE" .pdb)
        obabel "$FILE" -O "$OUTPUT_DIR/${BASENAME}.smi"
    done
"""

import subprocess
import sys
from pathlib import Path

# ───────────────────────────────────────────────────────────────
INPUT_DIR  = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PLIP_ACTIVE_MOVE")
OUTPUT_DIR = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/ACTIVE_PDB_to_SMILE")
OBABEL_EXE = "obabel"     # change to "obabel3" if that’s your executable
# ───────────────────────────────────────────────────────────────

# 1.  Validate input folder and gather PDB files
if not INPUT_DIR.is_dir():
    sys.exit(f"❌ Input directory not found: {INPUT_DIR}")

pdb_files = sorted(INPUT_DIR.glob("*.pdb"))
if not pdb_files:
    sys.exit(f"❌ No .pdb files found in {INPUT_DIR}")

# 2.  Ensure output folder exists
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print(f"▶ Converting {len(pdb_files)} PDB file(s) to SMILES …\n")

# 3.  Convert each PDB → SMILES with Open Babel
for pdb in pdb_files:
    basename = pdb.stem
    smiles_path = OUTPUT_DIR / f"{basename}.smi"

    cmd = [
        OBABEL_EXE,
        str(pdb),            # input PDB
        "-O", str(smiles_path),  # output SMILES
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ Failed on {pdb.name}\n{result.stderr}")
        sys.exit(result.returncode)

    print(f"  ✅ {pdb.name}  →  {smiles_path.name}")

print(f"\n🎉 Conversion complete! All SMILES files are in '{OUTPUT_DIR}'.")

