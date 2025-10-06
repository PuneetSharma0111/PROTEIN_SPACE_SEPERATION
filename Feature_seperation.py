#!/usr/bin/env python3
# run_klekota20_prediction.py
# --------------------------------------------------------------
# Predict actives/inactives using top-20 PubChemFPs + H2O model
# --------------------------------------------------------------

import pandas as pd
import h2o
from pathlib import Path

# ---------- paths (edit if yours differ) ----------------------
DATA_FILE   = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/PubCHEM_CHEMICAL_1_ACTIVE_with_energy.csv"
TOP20_FILE  = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/kelkoth_train_top_20_vars.csv"
MODEL_PATH  = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/StackedEnsemble_model"          # folder or .zip from h2o.save_model()

OUT_HITS    = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Predicted_hits.csv"
OUT_NONHITS = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Predicted_nonhits.csv"

# ---------- 1. load the data ----------------------------------
print("🔹 Reading fingerprint table …")
df = pd.read_csv(DATA_FILE)

print("🔹 Reading top-20 feature list …")
top20 = pd.read_csv(TOP20_FILE)["variable"].tolist()      # column name is exactly 'variable'

# ---------- 2. sanity-check -----------------------------------
missing = [c for c in top20 if c not in df.columns]
if missing:
    raise ValueError(
        f"\n❌  These top-20 columns are missing in {DATA_FILE}:\n{missing}\n"
        "Make sure column names in kelkoth_train_top_20_vars.csv match the headers in DL_klekota0.csv."
    )
print("✅  All 20 fingerprint bits found.")

# keep only those 20 columns (order preserved)
X_df = df[top20].copy()

# ---------- 3. start H2O & load model -------------------------
print("🔹 Initialising H2O …")
h2o.init()

print(f"🔹 Loading model from “{MODEL_PATH}” …")
model = h2o.load_model(MODEL_PATH)

# convert to H2OFrame **in the same column order**
hf = h2o.H2OFrame(X_df)

print("🔹 Scoring …")
preds = model.predict(hf)          # “predict” col (0 / 1 label)

# ---------- 4. attach predictions & split ---------------------
df["Prediction"] = h2o.as_list(preds)["predict"]

hits_df     = df[df["Prediction"] == 1]
nonhits_df  = df[df["Prediction"] == 0]

hits_df.to_csv(OUT_HITS,     index=False)
nonhits_df.to_csv(OUT_NONHITS, index=False)

print(f"✅  Hits  written to {OUT_HITS}     ({len(hits_df)} molecules)")
print(f"✅  Non-hits written to {OUT_NONHITS} ({len(nonhits_df)} molecules)")

h2o.shutdown(prompt=False)

