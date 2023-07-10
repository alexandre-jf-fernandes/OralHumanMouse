from numba import jit, cuda
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scanpy as sc 
import anndata as ad
import os
import torch
sc.settings.verbosity = 3             # verbosity: errors (0), warnings (1), info (2), hints (3)
sc.logging.print_header()
sc.settings.set_figure_params(dpi=100, dpi_save=1500, format='png', facecolor='white', color_map='Reds')

adata=sc.read_h5ad('HB_leiden.h5ad')
print(adata)
adata.uns['log1p']['base']=None
manual=adata.copy()
print(torch.cuda.is_available())

@cuda.jit
def rank_genes():
    sc.tl.rank_genes_groups(manual, groupby = 'leiden')
    rank_genes50 = pd.DataFrame(manual.uns['rank_genes_groups']['names']).head(50)
    rank_genes50.to_excel('Top50genes_Human_Buccal.xlsx')
    rank_genes50.to_csv('Top50genes_Human_Buccal.csv')


def highly_genes_per_cluster(adata, column: str):   
    highly_genes_table=pd.DataFrame()
    for cluster in adata.obs[column].unique():    
        clusters=adata[adata.obs[column]==cluster]
        sc.pl.highest_expr_genes(clusters, n_top=30, show=False)
        clusters.var['total_expression'] = clusters.X.sum(0)
        data=clusters.var['total_expression'].nlargest(30)
        highly_genes_table[cluster]=data.index
    highly_genes_table.reset_index(drop=True, inplace=True)
    highly_genes_table.to_excel(os.path.join('gene_table.xlsx'))
    highly=pd.read_excel('gene_table.xlsx', index_col='Unnamed: 0')
    integers =list(map(int, highly.columns))
    integers.sort()
    order_columns = [str(integer) for integer in integers]
    highly=highly.reindex(columns=order_columns)
    highly.to_excel('gene_table.xlsx')
    highly.to_csv('gene_table.csv')

rank_genes()
highly_genes_per_cluster(adata, 'leiden', 'h5ad')
adata=manual
marker_genes={
         'Epithelial cells': ['LGALS7', 'KRT5', 'KRT14', 'PERP', 'SFN', 'EPCAM', 'KRT19', 'PERP', 'KRT8', 'KRT18'], 
         'Fibroblasts': ['PTN', 'DCN', 'LUM', 'COL3A1', 'THY1', 'PDGFRA', 'COL1A1', 'GSN', 'MFAP5', 'APCDD1', 'POSTN'], 
         'Immune cells': ['PTPRC', 'CD52', 'CD74', 'CD68', 'TYROBP', 'SRGN'], 
         'Vascular cells': ['PECAM1', 'TIE1', 'ENTPD1', 'FLT4'], 
         'Endothelial cells': ['CD34', 'TEK', 'VWF', 'ACE'],
         'Muscle cells': ['DES', 'PAX3', 'MYLPF', 'TNNI2', 'TNNC2', 'TNNT3', 'GNAS', 'TPM2'], 
         'Mural cells': ['RGS5', 'ACTA2', 'PECAM1', 'NOTCH3', 'PDGFRB'], 
         'Erythrocytes': [ 'HBZ', 'HBG2', 'HBA2', 'HBA1', 'MT1G', 'ALAS2'], 
         'Chondrocytes': ['SOX5', 'SOX6', 'SOX9', 'COL9A3', 'PDGFRA', 'MIA'], 
         'Schwann cells': ['MPZ', 'PLP1', 'SOX10', 'CRYAB', 'MAL'], }
sc.pl.dotplot(adata, marker_genes, groupby='leiden', save = 'genes')