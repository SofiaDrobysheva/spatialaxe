#!/usr/bin/env python3
"""Denoise spatial transcriptomics data with ResolVI."""

import argparse

import scanpy as sc
import spatialdata as sd
import scvi
from scviva.model import ResolVI


def main():
    parser = argparse.ArgumentParser(
        description="Denoise spatial transcriptomics data with ResolVI"
    )
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max_epochs", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--keep_intermediates", action="store_true")
    args = parser.parse_args()

    scvi.settings.seed = args.seed

    # Load SpatialData and access the AnnData table
    sdata = sd.read_zarr(args.input)
    adata = sdata.tables["table"]

    # Filter low-count cells - ResolVI requires at least 5 counts per cell
    n_before = adata.n_obs
    sc.pp.filter_cells(adata, min_counts=5)
    print(f"Removed {n_before - adata.n_obs} low-count cells")

    # Register raw counts and compute spatial neighbours
    ResolVI.setup_anndata(
        adata,
        prepare_data_kwargs={"spatial_rep": "spatial"},
    )

    # Train ResolVI
    model = ResolVI(adata)
    model.train(max_epochs=args.max_epochs)

    # Store corrected expression
    adata.layers["resolvi_corrected"] = (
        model.get_normalized_expression(return_numpy=True)
    )

    # Store corrected latent representation
    adata.obsm["X_resolvi"] = model.get_latent_representation()

    # Optionally retain computational intermediates
    if not args.keep_intermediates:
        for key in [
            "X_spatial",          # Duplicate of original spatial coordinates
            "index_neighbor",     # Indices of spatial neighbours for each cell
            "distance_neighbor",  # Distances to spatial neighbours for each cell
        ]:
            adata.obsm.pop(key, None)

    # Save the updated SpatialData object
    sdata.write(args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
