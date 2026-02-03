# -*- coding: utf-8 -*-
"""
Created on Mon Apr 14 12:59:20 2025

@author: baehr
"""

import pandas as pd
import matplotlib.pyplot as plt
from functools import reduce

# Double font size globally
plt.rcParams.update({
    "font.size": 20
})


# Set bin size (1kb)
bin_size = 1000

# File paths and sample labels
sample_files = {
    "M1": r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\m1-1212_obs-min3.tab",
}

# Load and bin each sample
binned_dfs = []
for sample_name, file_path in sample_files.items():
    df = pd.read_csv(file_path, sep="\t", header=None,
                     names=["chr", "pos", "base", "strand", "cov1", "cov2", "cov3", "cov4"])
    
    # Total coverage
    df["coverage"] = df[["cov1", "cov2", "cov3", "cov4"]].sum(axis=1)
    
    # Bin by genome position
    df["bin"] = df["pos"] // bin_size
    binned = df.groupby("bin")["coverage"].mean().reset_index()
    binned.columns = ["bin", sample_name]
    binned_dfs.append(binned)

# Merge all binned DataFrames on 'bin'
merged = reduce(lambda left, right: pd.merge(left, right, on="bin", how="outer"), binned_dfs)
merged = merged.sort_values("bin").fillna(0)
merged["bin_start"] = merged["bin"] * bin_size

# Add small constant to avoid log(0)
for sample_name in sample_files:
    merged[sample_name] = merged[sample_name] + 1e-6

# Save the merged data to CSV (optional)
merged.to_csv("binned_coverage_all_samples.csv", index=False)

# Plot: stacked subplots (even for 1 sample)
fig, axes = plt.subplots(nrows=len(sample_files), ncols=1, figsize=(15, 4), sharex=True)

# If only one axis, make it a list so we can iterate over it
if len(sample_files) == 1:
    axes = [axes]

for sample_name, ax in zip(sample_files.keys(), axes):
    ax.scatter(merged["bin_start"], merged[sample_name], s=2, alpha=0.7)
    ax.set_ylabel("Sequence depth")
    ax.set_yscale("log")
    ax.set_ylim(1e0, 1e6)  # Log range: 10^0 (1) to 10^6
    ax.grid(True, which='both', linestyle='--', linewidth=0.5)

axes[-1].set_xlabel(r"$\it{E.\ coli}$ Genome Position (Mbp)")
plt.suptitle("DNA Circle-seq Genome Coverage Is Non-uniform (1kb bins)", y=0.92)
plt.tight_layout()
plt.show()

