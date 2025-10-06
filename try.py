#!/usr/bin/env python3
# run_klekota20_prediction.py
# --------------------------------------------------------------
# Predict actives/inactives using top-20 PubChemFPs + H2O model
# with probability scores for better separation
# --------------------------------------------------------------

import pandas as pd
import h2o
from pathlib import Path
import numpy as np

# ---------- paths (edit if yours differ) ----------------------
DATA_FILE   = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/PubCHEM_CHEMICAL_1_ACTIVE_with_energy.csv"
TOP20_FILE  = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/kelkoth_train_top_20_vars.csv"
MODEL_PATH  = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/FIND/StackedEnsemble_model"          # folder or .zip from h2o.save_model()

OUT_HITS    = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Predicted_hits.csv"
OUT_NONHITS = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/Predicted_nonhits.csv"
OUT_ALL     = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/All_predictions_with_probabilities.csv"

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

print("🔹 Scoring with probabilities …")
preds = model.predict(hf)          # Returns predict, p0, p1 columns

# ---------- 4. attach predictions & probabilities -------------
preds_df = h2o.as_list(preds)

# Add all prediction columns to original dataframe
df["Prediction"] = preds_df["predict"].astype(int)
df["Probability_Active"] = preds_df["p1"]  # Probability of being active (class 1)
df["Probability_Decoy"] = preds_df["p0"]   # Probability of being decoy/inactive (class 0)
df["Confidence_Score"] = np.abs(preds_df["p1"] - 0.5) * 2  # Confidence score: 0-1 range

# ---------- 5. Apply confidence threshold for better separation -
# Use higher threshold for more reliable separation
CONFIDENCE_THRESHOLD = 0.7  # Adjust this value (0-1) for stricter/looser separation

high_conf_hits = df[(df["Prediction"] == 1) & (df["Probability_Active"] >= CONFIDENCE_THRESHOLD)]
high_conf_nonhits = df[(df["Prediction"] == 0) & (df["Probability_Decoy"] >= CONFIDENCE_THRESHOLD)]

# Also create standard classification (no confidence threshold)
hits_df = df[df["Prediction"] == 1]
nonhits_df = df[df["Prediction"] == 0]

# ---------- 6. Save results -----------------------------------
# Save all predictions with probabilities
df.to_csv(OUT_ALL, index=False)

# Save high confidence predictions
high_conf_hits.to_csv(OUT_HITS.replace(".csv", "_high_confidence.csv"), index=False)
high_conf_nonhits.to_csv(OUT_NONHITS.replace(".csv", "_high_confidence.csv"), index=False)

# Save standard predictions
hits_df.to_csv(OUT_HITS, index=False)
nonhits_df.to_csv(OUT_NONHITS, index=False)

# ---------- 7. Print comprehensive summary --------------------
print("\n" + "="*60)
print("PREDICTION SUMMARY")
print("="*60)
print(f"Total molecules processed: {len(df)}")
print(f"Standard hits (class 1): {len(hits_df)}")
print(f"Standard non-hits (class 0): {len(nonhits_df)}")
print(f"High confidence hits (p_active ≥ {CONFIDENCE_THRESHOLD}): {len(high_conf_hits)}")
print(f"High confidence non-hits (p_decoy ≥ {CONFIDENCE_THRESHOLD}): {len(high_conf_nonhits)}")
print(f"Uncertain predictions: {len(df) - len(high_conf_hits) - len(high_conf_nonhits)}")

# Print probability distribution
print("\nProbability Statistics:")
print(f"Active probability - Mean: {df['Probability_Active'].mean():.3f}, "
      f"Std: {df['Probability_Active'].std():.3f}")
print(f"Active probability range: [{df['Probability_Active'].min():.3f}, "
      f"{df['Probability_Active'].max():.3f}]")

print(f"\n✅  All predictions with probabilities written to {OUT_ALL}")
print(f"✅  High confidence hits written to {OUT_HITS.replace('.csv', '_high_confidence.csv')}")
print(f"✅  High confidence non-hits written to {OUT_NONHITS.replace('.csv', '_high_confidence.csv')}")
print(f"✅  Standard hits written to {OUT_HITS}")
print(f"✅  Standard non-hits written to {OUT_NONHITS}")

h2o.shutdown(prompt=False)
