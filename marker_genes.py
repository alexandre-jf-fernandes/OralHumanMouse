import pandas as pd

#path=input('File?')
csv=pd.read_csv('/Users/alexandrefernandes/Library/CloudStorage/OneDrive-UniversidadedeLisboa/Thesis/human/buccal/Top50genes_Human_Buccal.csv', index_col='Unnamed: 0')


marker_genes={
         'Epithelial cells': ['LGALS7', 'KRT5', 'KRT14', 'PERP', 'SFN', 'EPCAM', 'KRT19', 'PERP', 'KRT8', 'KRT18'], 
         'Fibroblasts': ['PTN', 'DCN', 'LUM', 'COL3A1', 'THY1', 'PDGFRA', 'COL1A1', 'GSN', 'MFAP5', 'APCDD1', 'POSTN'], 
         'Immune cells': ['PTPRC', 'CD52', 'CD74', 'CD68', 'TYROBP', 'SRGN'], 
         'Vascular cells': ['PECAM1', 'TIE1', 'ENTPD1', 'FLT4'], 
         'Endothelial cells': ['CD34', 'TEK', 'VWF', 'ACE'],
         'Muscle cells': ['DES', 'PAX3', 'MYL1', 'MYLPF', 'TNNI2', 'TNNC2', 'TNNT3', 'GNAS', 'TPM2'], 
         'Mural cells': ['RGS5', 'ACTA2', 'PECAM1', 'NOTCH3', 'PDGFRB'], 
         'Erythrocytes': ['HBE1', 'HBZ', 'HBG2', 'HBG1', 'HBA2', 'HBA1', 'MT1G', 'ALAS2'], 
         'Chondrocytes': ['SOX5', 'SOX6', 'SOX9', 'COL2A1', 'COL9A3', 'PDGFRA', 'MIA'], 
         'Schwann cells': ['MPZ', 'PLP1', 'SOX10', 'CRYAB', 'MAL'], }
marker_genes_mouse={
        'Epithelial cells': ['Lgals7','Krt5','Krt14','Perp','Sfn','Epcam','Krt19','Perp','Krt8','Krt18'], 
        'Fibroblasts': ['Ptn','Dcn','Lum','Col3a1','Thy1','Pdgfra','Col1a1','Gsn','Mfap5','Apcdd1','Postn'], 
        'Immune cells': ['Ptprc','Cd52','Cd74','Cd68','Tyrobp','Srgn',], 
        'Vascular cells': ['Pecam1','Tie1','Entpd1','Flt4',], 
        'Muscle cells':['Des','Pax7','Pax3','Myl1','Mylpf','Tnni2','Tnnc2','Tnnt3','Gnas','Tpm2'],
        'Mural cells':['Rgs5','Acta2','Pecam1','Notch3','Pdgfrb'],
        'Erythrocytes': ['Hbe1','Hbz','Hbg2','Hbg1','Hba2','Hba1','Mt1g','Alas2'], 
        'Chondrocytes':['Sox5','Sox6','Sox9','Col2a1','Col9a3','Pdgfra','Mia'],
        'Schwann cells': ['Mpz','Plp1','Sox10','Cryab','Mal'],
        'Salivary gland cells':['Muc5b','Cd24a','Krt8','Krt18','Bpifb2','Bpifa2',]}


epi_list={
    'Proliferative':['Top2a','Mki67','Cdc20','Tp2','Ccdc3','Gmnn'],
    'Basal cells':['Cxcl14','Krt19','Col7a1','Dsc2','Dsc3','Krt6a','Krt5','Krt14','Krt16','Cdh3','Cd44','Krt15','Itgb4','Col17a1','Col17a2'],
    'Myoepithelial ':['Acta2','Tgln'],
    'Luminal':['Xbp1','Upk3a','Upk3b','Upk2','Upk1a','Upk1b','Pparg','Krt20','Gata3','Foxa1','Fgfr3','Erbb3','Erbb2','Cyp2j2','Snx31'],
    'Proliferative':['Ki67','Krt13','Adam','Odam','Krt76','Krt1','Krt2','Krt4','Krt23','Krt6a','Krt6b','Krtdap'],
    'Quiscent region':['Lrig1','Sox2','Sox9'],
    'Suprabasal':['Lgfbp5','Krt23'],
    'stem cells':['Bmi1','Ascl2','Tfcp2l1','Procr','Patz1'],
    'Neuroglia':['Sox10','Plp1','Gfap','S100b'],
    'Cycling cells':['Lor','Flg','Itga6','Wnt3a','Wnt10a','Wnt4','Sbsn','Dmkn','Lgr6','Gli1','Lef1']}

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