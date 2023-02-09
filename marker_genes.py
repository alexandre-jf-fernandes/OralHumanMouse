import pandas as pd


csv=pd.read_csv('/Users/alexandrefernandes/Library/CloudStorage/OneDrive-UniversidadedeLisboa/Thesis/human/buccal/Top30genes_Human_Buccal.csv', index_col='Unnamed: 0')


marker_genes={
        'Epidermal cells': ["KRT5",	"KRT14", "EPCAM", "KRT15"],
        'Fibroblasts and fibroblast-like cells':["PDGFRA","TWIST2","LUM","COL3A1","DCN","COL1A1","GSN"],
        'Immune cells':["PTPRC","FCER1G","CD74","TYROBP","CD52","H2-AB1","LYZ2","H2-AA","CTSS","H2-EB1"],
        'Vascular cells':["PECAM1","LYVE1","FABP4","EGFL7","TSPAN13","IFITM3","IGFBP7","CLDN5","ESAM","GNG11","ECSCR"],
        'Neural-crest derived cells':["SEPP1","SEC11C","BACE2","SLC24A5","NPY"],
        'Erythrocytes':["HBB-BS","HBA-A1","HBA-A2","ALAS2"],
        'Skeletal muscle':["PAX7","DES"],
        'Pericytes':["RGS5","NOTCH3"],
        'Schwann cells':["PLP1","SOX10","FOXD3"]
    }
marker_genes_mouse={
        'Epidermal cells': ['Krt5', 'Krt14', 'Epcam', 'Krt15'], 
        'Fibroblasts and fibroblast-like cells': ['Pdgfra', 'Twist2', 'Lum', 'Col3A1', 'Dcn', 'Col1A1', 'Gsn'], 
        'Immune cells': ['Ptprc', 'Fcer1G', 'Cd74', 'Tyrobp', 'Cd52', 'H2-Ab1', 'Lyz2', 'H2-Aa', 'Ctss', 'H2-Eb1'], 
        'Vascular cells': ['Pecam1', 'Lyve1', 'Fabp4', 'Egfl7', 'Tspan13', 'Ifitm3', 'Igfbp7', 'Cldn5', 'Esam', 'Gng11', 'Ecscr'], 
        'Neural-crest derived cells': ['Sepp1', 'Sec11C', 'Bace2', 'Slc24A5', 'Npy'], 
        'Erythrocytes': ['Hbb-Bs', 'Hba-A1', 'Hba-A2', 'Alas2'], 
        'Skeletal muscle': ['Pax7', 'Des'], 
        'Pericytes': ['Rgs5', 'Notch3'], 
        'Schwann cells': ['Plp1', 'Sox10', 'Foxd3']}

type_csv=input('The csv is from human? y or another key')
if type_csv == 'y':
    for cell_type, genes in marker_genes.items():
        matches = csv.columns[csv.isin(genes).any(axis=0)]
        print(f"Cell type: {cell_type}")
        print(matches, '\n')
else:
    for cell_type, genes in marker_genes_mouse.items():
        matches = csv.columns[csv.isin(genes).any(axis=0)]
        print(f"Cell type: {cell_type}")
        print(matches, '\n')
print(len(csv.columns))

