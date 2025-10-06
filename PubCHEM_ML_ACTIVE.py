#!/usr/bin/env python3
"""
run_padel_klekota.py
--------------------
Invokes PaDEL‑Descriptor to generate Klekota–Roth fingerprints for
all structures in INPUT_DIR and saves the output CSV to OUTPUT_FILE.

Equivalent to:

  java -jar PaDEL-Descriptor.jar -fingerprints \
       -descriptortypes descriptors.xml \
       -dir  <INPUT_DIR> \
       -file <OUTPUT_FILE>
"""

import subprocess
import sys
from pathlib import Path

# ───────────────────────────────────────────────────────────────
PADEL_JAR     = Path("/home/vishal/A_HIOT_NEW/PaDEL-Descriptor/PaDEL-Descriptor.jar")
DESCRIPTORS_XML = Path("/home/vishal/A_HIOT_NEW/PaDEL-Descriptor/descriptors.xml")

INPUT_DIR     = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/ACTIVE_PDB_to_SMILE")
OUTPUT_FILE   = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/PLIP_COMPLEX_ML/PubCHEM_ML_ACTIVE/PubCHEM_CHEMICAL_1.csv")
JAVA_EXE      = "java"   # full path if 'java' isn't on PATH
# ───────────────────────────────────────────────────────────────

# 1. Sanity checks
for p, label in [(PADEL_JAR, "PaDEL JAR"),
                 (DESCRIPTORS_XML, "descriptors.xml"),
                 (INPUT_DIR, "Input directory")]:
    if not p.exists():
        sys.exit(f"❌ {label} not found: {p}")

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# 2. Build PaDEL command
cmd = [
    JAVA_EXE, "-jar", str(PADEL_JAR),
    "-fingerprints",
    "-descriptortypes", str(DESCRIPTORS_XML),
    "-dir", str(INPUT_DIR),
    "-file", str(OUTPUT_FILE),
]

print("▶ Running PaDEL‑Descriptor:")
print(" ", " \\\n   ".join(cmd), "\n")

# 3. Run and capture output
result = subprocess.run(cmd, text=True)

if result.returncode == 0:
    print(f"✅ Fingerprints written to: {OUTPUT_FILE}")
else:
    print("❌ PaDEL‑Descriptor returned an error.")
    sys.exit(result.returncode)

