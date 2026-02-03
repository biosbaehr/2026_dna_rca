# -*- coding: utf-8 -*-
"""
Created on Mon Apr 14 12:35:06 2025

@author: baehr
"""

import pandas as pd
import matplotlib.pyplot as plt

# Double font size globally
plt.rcParams.update({
    "font.size": 20
})

# File path
file_path = r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\Liquid_ma_ancestor_coverage_info.txt"

# Load the data
df = pd.read_csv(file_path, sep="\t", header=None, names=["chrom", "position", "coverage"])

# Bin size
bin_size = 1000
df["bin"] = df["position"] // bin_size

# Compute mean coverage per bin
binned = df.groupby("bin")["coverage"].mean().reset_index()
binned["bin_start"] = binned["bin"] * bin_size

# Add small offset to avoid log(0)
binned["coverage"] = binned["coverage"] + 1e-6

# Plot in same style as multi-sample genome tracks
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(15, 4), sharex=True)

ax.scatter(binned["bin_start"], binned["coverage"], s=2, alpha=0.7, color="C0")
ax.set_ylabel("Sequence depth")
ax.set_yscale("log")
ax.set_ylim(1e0, 1e6)
ax.grid(True, which='both', linestyle='--', linewidth=0.5)

ax.set_xlabel(r"$\it{E.\ coli}$ Genome Position (Mbp)")
plt.suptitle("Standard Illumina Paired-End Genome Coverage Is Uniform (1kb bins)", y=0.92)
plt.tight_layout()
plt.show()
