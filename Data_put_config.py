#!/usr/bin/env python3
"""
update_config_from_conf.py

Copy the docking‐box parameters from conf.txt → config.txt
without altering conf.txt.

Only these keys are synced:
    center_x, center_y, center_z,
    size_x,   size_y,   size_z
"""

from pathlib import Path
import re
import sys

# ───────────── EDIT PATHS IF NEEDED ─────────────
CONF_TXT   = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/CONFIGURE_FILE/conf.txt")      # source (kept untouched)
CONFIG_TXT = Path("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/CONFIGURE_FILE/config.txt")    # destination (will be updated)
# ────────────────────────────────────────────────

if not CONF_TXT.is_file():
    sys.exit(f"❌ Source file not found: {CONF_TXT}")
if not CONFIG_TXT.is_file():
    sys.exit(f"❌ Destination file not found: {CONFIG_TXT}")

# 1. Read box parameters from conf.txt -----------------------------------------
box_keys = ["center_x", "center_y", "center_z",
            "size_x",   "size_y",   "size_z"]

pattern = re.compile(rf"^({'|'.join(box_keys)})\s*=\s*(\S+)", re.I)

new_values = {}      # key → value (as string, keep exact)
with CONF_TXT.open() as fh:
    for line in fh:
        m = pattern.match(line.strip())
        if m:
            key, val = m.groups()
            new_values[key.lower()] = val

if len(new_values) < len(box_keys):
    missing = [k for k in box_keys if k not in new_values]
    sys.exit(f"❌ Missing keys in {CONF_TXT}: {', '.join(missing)}")

# 2. Update config.txt ---------------------------------------------------------
updated_lines = []
with CONFIG_TXT.open() as fh:
    for line in fh:
        m = pattern.match(line.strip())
        if m:
            key = m.group(1).lower()
            # replace with value taken from conf.txt
            updated_lines.append(f"{key} = {new_values[key]}\n")
        else:
            updated_lines.append(line)

# 3. Write back to config.txt ---------------------------------------------------
CONFIG_TXT.write_text("".join(updated_lines))

print(f"✅ Updated {CONFIG_TXT} with box parameters from {CONF_TXT}")

