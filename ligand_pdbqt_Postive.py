#!/usr/bin/env python3
"""
ligand_pdbqt.py   (fixed)

Convert all .sdf files in INPUT_FOLDER to .pdbqt using Open Babel 3,
saving into OUTPUT_FOLDER.

Edit INPUT_FOLDER and OUTPUT_FOLDER below.
"""

import subprocess
import sys
from pathlib import Path

# ───────────────────────────────────────────────────────────────
INPUT_FOLDER  = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/LIGANDS"   # where your .sdf files are
OUTPUT_FOLDER = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/LIGAND_PREPROCESSING/LIGAND_PREPROCESSING"     # where .pdbqt files go
OBABEL_EXE    = "obabel"                              # or "obabel3" if needed
# ───────────────────────────────────────────────────────────────

inp_dir  = Path(INPUT_FOLDER).expanduser().resolve()
out_dir  = Path(OUTPUT_FOLDER).expanduser().resolve()

if not inp_dir.is_dir():
    sys.exit(f"❌ Input folder not found: {inp_dir}")

out_dir.mkdir(parents=True, exist_ok=True)
sdf_files = list(inp_dir.glob("*.sdf"))

if not sdf_files:
    sys.exit(f"❌ No .sdf files found in {inp_dir}")

# Open Babel flags that stay the same for every file
COMMON_FLAGS = [
    "--gen3D",
    "--partialcharge", "gasteiger",
    "--minimize",
    "--ff", "MMFF94s",
    "--steps", "500",
]

for sdf in sdf_files:
    pdbqt_path = out_dir / f"{sdf.stem}.pdbqt"

    cmd = [
        OBABEL_EXE,
        str(sdf),               # input file
        "-O", str(pdbqt_path),  # output file
        *COMMON_FLAGS           # unpack common flags
    ]

    print(f"▶ Converting {sdf.name} → {pdbqt_path.name}")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ Conversion failed for {sdf.name}\n{result.stderr}")
        sys.exit(result.returncode)

print(f"✅ Converted {len(sdf_files)} files → {out_dir}")


