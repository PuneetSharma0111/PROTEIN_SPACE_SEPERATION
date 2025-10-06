import os
import re

INPUT_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/ACTIVE_Docking_Results"
OUTPUT_DIR = "/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/ACTIVE_DOCKING_RESULTS/ACTIVE_SPLIT_BASED_OF_ENERGY_.75"
ENERGY_THRESHOLD = -5.5  # kcal/mol

def parse_poses(pdbqt_file):
    with open(pdbqt_file, 'r') as file:
        content = file.readlines()

    poses = []
    energies = []
    current_pose = []

    for line in content:
        if line.startswith("MODEL"):
            current_pose = [line]
        elif line.startswith("ENDMDL"):
            current_pose.append(line)
            poses.append(current_pose)
        elif current_pose:
            current_pose.append(line)
            if line.startswith("REMARK VINA RESULT:"):
                energy = float(line.split()[3])
                energies.append(energy)

    return poses, energies

def save_filtered_poses(poses, energies, output_dir, energy_threshold, prefix):
    best_idx = None
    best_energy = float('inf')
    for i, energy in enumerate(energies):
        if energy is not None and energy < best_energy:
            best_energy = energy
            best_idx = i

    if best_idx is not None and best_energy < energy_threshold:
        best_pose = poses[best_idx]
        filename = f"{prefix}_pose_best_energy_{best_energy:.2f}.pdbqt"
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w') as out_file:
            out_file.writelines(best_pose)
        print(f"✅ {prefix}: Saved best pose with energy = {best_energy:.2f} kcal/mol to: {filepath}")
    else:
        print(f"⚠️ {prefix}: No pose met energy threshold ({energy_threshold} kcal/mol).")

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    for filename in os.listdir(INPUT_DIR):
        if filename.endswith(".pdbqt"):
            prefix = os.path.splitext(filename)[0]
            filepath = os.path.join(INPUT_DIR, filename)
            poses, energies = parse_poses(filepath)
            save_filtered_poses(poses, energies, OUTPUT_DIR, ENERGY_THRESHOLD, prefix)

if __name__ == "__main__":
    main()


