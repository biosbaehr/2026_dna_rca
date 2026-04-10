# -*- coding: utf-8 -*-
"""
Created on Fri Apr 18 09:44:37 2025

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
    "M1": r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\m1-1212_obs-min3.tab",
    "M2": r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\m2-1212_obs-min3.tab",
    "M3": r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\m3-1212_obs-min3.tab",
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

# Add small constant to avoid log(0) and compute total coverage
for sample_name in sample_files:
    merged[sample_name] += 1e-6

merged["total_coverage"] = merged[list(sample_files.keys())].sum(axis=1)

# Save to CSV (optional)
merged.to_csv("summed_binned_coverage.csv", index=False)

# Plot: Total (summed) coverage
fig, ax = plt.subplots(figsize=(15, 4), sharex=True)

ax.scatter(merged["bin_start"], merged["total_coverage"], s=2, alpha=0.7, color="C0")
ax.set_ylabel("Summed sequence depth")
ax.set_yscale("log")
ax.set_ylim(1e0, 1e6)
ax.grid(True, which='both', linestyle='--', linewidth=0.5)

ax.set_xlabel(r"$\it{E.\ coli}$ Genome Position (Mbp)")
ax.ticklabel_format(style='plain', axis='x')  # Disable sci notation on X axis

plt.suptitle("Summed DNA RCA Genome Coverage (1kb bins)", y=0.92)
plt.tight_layout()
plt.show()

# Add small constant to avoid log(0) and compute total coverage
for sample_name in sample_files:
    merged[sample_name] += 1e-6

merged["total_coverage"] = merged[list(sample_files.keys())].sum(axis=1)

# ✅ Export the X and Y axis data to CSV
merged[["bin_start", "total_coverage"]].to_csv(
    r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\summed_coverage_plot_data.csv",
    index=False)

