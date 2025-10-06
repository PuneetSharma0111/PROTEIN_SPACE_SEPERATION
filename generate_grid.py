from biopandas.pdb import PandasPdb

def get_grid_box(pdbqt_file):
    # Read .pdbqt file and extract only ATOM lines
    with open(pdbqt_file, "r") as f:
        pdb_lines = [line for line in f if line.startswith("ATOM")]

    # Write these lines into a temporary .pdb file
    with open("temp.pdb", "w") as f:
        f.writelines(pdb_lines)

    # Now read this cleaned .pdb file using BioPandas
    ppdb = PandasPdb().read_pdb("temp.pdb")
    atoms = ppdb.df['ATOM'][['x_coord', 'y_coord', 'z_coord']]

    center_x = atoms['x_coord'].mean()
    center_y = atoms['y_coord'].mean()
    center_z = atoms['z_coord'].mean()

    size_x = atoms['x_coord'].max() - atoms['x_coord'].min() + 10
    size_y = atoms['y_coord'].max() - atoms['y_coord'].min() + 10
    size_z = atoms['z_coord'].max() - atoms['z_coord'].min() + 10

    print(f"center_x = {center_x}, center_y = {center_y}, center_z = {center_z}")
    print(f"size_x = {size_x}, size_y = {size_y}, size_z = {size_z}")

    with open("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/CONFIGURE_FILE/conf.txt", "w") as f:
        f.write(f"center_x = {center_x}\ncenter_y = {center_y}\ncenter_z = {center_z}\n")
        f.write(f"size_x = {size_x}\nsize_y = {size_y}\nsize_z = {size_z}\n")

# Run the function
get_grid_box("/home/vishal/A_HIOT_NEW/AUTOMATION_PROTEIN_SPACE_SEPERATION/AUTOMATION_DATA/Protein_PREprocessig/PROTEIN_PREPROCESSING/new_protein.pdbqt")

