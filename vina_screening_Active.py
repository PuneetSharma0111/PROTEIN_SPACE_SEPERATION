#!/usr/bin/env python3
"""
vina_screening.py
-----------------
Iterates over every *.pdbqt ligand in LIGAND_DIR and docks it with
AutoDock Vina, saving each result and log file in OUTPUT_DIR.

Equivalent to the original Bash loop:

    mkdir -p "$OUTPUT_DIR"
    for LIGAND in "$LIGAND_DIR"/*.pdbqt; do
        BASENAME=$(basename "$LIGAND" .pdbqt)
        vina --config "$CONFIG" --ligand "$LIGAND" \
             --out "$OUTPUT_DIR/${BASENAME}out.pdbqt" \
             >  "$OUTPUT_DIR/${BASENAME}out.log" 2>&1
    done
"""

import subprocess
import sys
from pathlib import Path

# ───────────────────────────────────────────────────────────────
# 🔧 EDIT THESE PATHS AS NEEDED
RECEPTOR   = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING/new_protein.pdbqt")
CONFIG     = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/CONFIGURE_FILE/config.txt")
LIGAND_DIR = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/LIGAND_PREPROCESSING/LIGAND_PREPROCESSING")
OUTPUT_DIR = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/ACTIVE_Docking_Results")
VINA_EXE   = "vina"          # change if vina is in a non‑standard location
# ───────────────────────────────────────────────────────────────

# 1 Sanity checks
if not CONFIG.is_file():
    sys.exit(f"❌ Config file not found: {CONFIG}")
if not LIGAND_DIR.is_dir():
    sys.exit(f"❌ Ligand directory not found: {LIGAND_DIR}")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ligands = sorted(LIGAND_DIR.glob("*.pdbqt"))
if not ligands:
    sys.exit(f"❌ No .pdbqt ligands found in {LIGAND_DIR}")

print(f"▶ Docking {len(ligands)} ligand(s)…\n")

# 2 Dock each ligand
for lig_path in ligands:
    basename = lig_path.stem           # filename without extension
    out_pdbqt = OUTPUT_DIR / f"{basename}out.pdbqt"
    out_log   = OUTPUT_DIR / f"{basename}out.log"

    cmd = [
        VINA_EXE,
        "--config", str(CONFIG),
        "--ligand", str(lig_path),
        "--out",    str(out_pdbqt),
    ]

    print(f"• Docking {basename} …")
    result = subprocess.run(cmd, capture_output=True, text=True)

    # Write Vina’s stdout/stderr to log file
    out_log.write_text(result.stdout + "\n" + result.stderr)

    if result.returncode != 0:
        print(f"  ❌ {basename}: Vina exited with code {result.returncode} "
              f"(see {out_log.name})")
    else:
        print(f"  ✅ {basename} done.")

print("\n🎉 Docking process completed!")

