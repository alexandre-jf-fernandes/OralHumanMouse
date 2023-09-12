import pandas as pd
import os

#path=input('File?')
csv=pd.read_csv('/Users/alexandrefernandes/Library/CloudStorage/OneDrive-UniversidadedeLisboa/Thesis/human/buccal/gene_table.csv', index_col='Unnamed: 0')
marker_genes={
         'Epithelial markers': ['LGALS7', 'KRT5', 'KRT14', 'KRT15', 'S100A2', 'CSTA','SPRR1B','PERP', 'SFN', 'EPCAM', 'KRT19', 'PERP', 'KRT8', 'KRT18', "BMI1", 'COL4A1', 'LRIG1', 'KRT76', 'TP63'], 
         'Fibroblasts': ['PTN', 'DCN', 'LUM', 'COL3A1', 'THY1', 'PDGFRA', 'COL1A1', 'GSN', 'MFAP5', 'APCDD1', 'POSTN'], 
         'Immune markers': ['PTPRC', 'CD52', 'CD74', 'CD68', 'TYROBP', 'SRGN'], 
         'Vascular markers': ['PECAM1', 'TIE1', 'ENTPD1', 'FLT4'], 
         'Endothelial markers': ['CD34', 'TEK', 'VWF', 'ACE'],
         'Muscle markers': ['DES', 'PAX3', 'MYL1', 'MYLPF', 'TNNI2', 'TNNC2', 'TNNT3', 'GNAS', 'TPM2'], 
         'Mural markers': ['RGS5', 'ACTA2', 'PECAM1', 'NOTCH3', 'PDGFRB'], 
         'Erythrocytes': ['HBE1', 'HBZ', 'HBG2', 'HBG1', 'HBA2', 'HBA1', 'MT1G', 'ALAS2'], 
         'Chondrocytes': ['SOX5', 'SOX6', 'SOX9', 'COL2A1', 'COL9A3', 'PDGFRA', 'MIA'], 
         'Schwann markers': ['MPZ', 'PLP1', 'SOX10', 'CRYAB', 'MAL'], }

marker_genes_mouse={
        'Epithelial markers': ['Lgals7','Krt5','Krt14','Perp','Sfn','Epcam','Krt19','Perp','Krt8','Krt18'], 
        'Fibroblasts': ['Ptn','Dcn','Lum','Col3a1','Thy1','Pdgfra','Col1a1','Gsn','Mfap5','Apcdd1','Postn'], 
        'Immune markers': ['Ptprc','Cd52','Cd74','Cd68','Tyrobp','Srgn',], 
        'Vascular markers': ['Pecam1','Tie1','Entpd1','Flt4',], 
        'Muscle markers':['Des','Pax7','Pax3','Myl1','Mylpf','Tnni2','Tnnc2','Tnnt3','Gnas','Tpm2'],
        'Mural markers':['Rgs5','Acta2','Pecam1','Notch3','Pdgfrb'],
        'Erythrocytes': ['Hbe1','Hbz','Hbg2','Hbg1','Hba2','Hba1','Mt1g','Alas2'], 
        'Chondrocytes':['Sox5','Sox6','Sox9','Col2a1','Col9a3','Pdgfra','Mia'],
        'Schwann markers': ['Mpz','Plp1','Sox10','Cryab','Mal'],
        'Salivary gland markers':['Muc5b','Cd24a','Krt8','Krt18','Bpifb2','Bpifa2']}
marker_genes_mouse_specific={
    'Mast markers':['Cma1','Ms4a2','Tpsab1','Tpsb2'],
    'Macrophages':['Ptprc','C1qc','C1qa','C1qb','Folr2','Apoe','Tyrobp','Cd14','Cd163','Cd68','Fcgr2a','Csf1r'],
    'Muscle early (progenitors)':['Myod1','Myf5','Pax7','Actc1','Pax3','Tnnt1','Ntf3','Chrna1'],
    'Muscle mid (starting to differentiate)':['Myog','Actc1','Chrnd','Chrng','Myod1','Chrna1','Des'],
    'Muscle late':['Des','Tnnc1','Tnnc2'],
    'Vascular smooth muscle':['Tagln'],
    'Pericytes':['Rgs5','Notch3','Pdgfrb'],
    'Vascular endothelial markers':['Flt1','Pecam1','Tie1','Crip2','Entpd1'],
    'Platelets':['Pf4','Ppbp','Gp9','Pecam1'],
    'Lymph vessel markers':['Pecam1','Flt4','Lyve1','Prox1','Pdpn','Ccl21','Tff3','Mmrn1']}


epi_list={
    'Proliferative cell':['Top2a','Mki67','Cdc20','Tp2','Ccdc3','Gmnn'],
    'Basal markers':['Krt5','Krt14','Lamb3','Krt15','Krt16','Igfbp5','Bmi1','Sox2','Lrig1','Gli1'],
    'Suprabasal markers':['Krt13','Lor','Flg','Sbsn','Krt76','Krt2','Odam','Krt6a','Krt1','Krt10','Krt2','Tspan8']}

type_csv=input('The csv is from human? y or another key ')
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
print('number of clusters',len(csv.columns))