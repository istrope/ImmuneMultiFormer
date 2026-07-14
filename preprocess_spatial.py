import scanpy as sc
import squidpy as sq
import spatialdata as sd
from spatialdata_io import xenium

from pathlib import Path
from typing import Literal
class SpatialProcessor:
    def __init__(
            self,
            path: Path ,
            technology: Literal['xenium','visium','merscope','slideseq','cosmx'] ,  
            min_counts: int = 10,
            min_cells: int = 5,
    ):
        self.min_counts = min_counts
        self.min_cells = min_cells
        self.technology = technology
        self.path = path

    def process_xenium(self):
        sdata = xenium(self.path)
        adata = sdata.tables['table']
        sc.pp.filter_cells(adata, min_counts=self.min_counts)
        sc.pp.filter_genes(adata, min_cells=self.min_cells)
        adata.layers["counts"] = adata.X.copy()
        sc.pp.normalize_total(adata, inplace=True)
        #sc.pp.log1p(adata)
        sq.gr.spatial_neighbors(adata, coord_type="generic", delaunay=True)
        return adata
    
    def process_visium(self):
        adata = sc.read_visium(self.path)
            
    def process_cosmx(path):
        adata = sq.datasets.merfish()
        

    def _process(self):
        if self.technology == 'xenium':
            self.process_xenium()
        if self.technology == 'visium':
            self.process_visium()
        if self.technology == 'cosmx':
            self.process_cosmx()

    _process()