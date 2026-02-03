# -*- coding: utf-8 -*-
"""
Created on Fri Jul 25 18:12:55 2025

@author: baehr
"""

# -*- coding: utf-8 -*-
"""
Updated for multiple samples in one CSV.
Created on 2025-07-26
@author: baehr
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
import matplotlib.ticker as ticker

# Input and output paths
input_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_3rep_unique_start_rows.csv"
output_dir = r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\processed"
os.makedirs(output_dir, exist_ok=True)

# Load data
df = pd.read_csv(input_file, sep=",")
bin_size = 1000

# Ensure position is integer
df['position'] = df['start'].astype(int)

# Track detailed mutation info
detailed_mutations = []

# Bin counts per sample
sample_bin_counts = defaultdict(lambda: defaultdict(int))
all_bin_indices = set()

for _, row in df.iterrows():
    sample = row['sample']
    pos = row['position']
    bin_index = pos // bin_size
    all_bin_indices.add(bin_index)

    sample_bin_counts[sample][bin_index] += 1
    detailed_mutations.append([sample, pos, bin_index])

# Sort bins
all_bin_indices = sorted(all_bin_indices)
full_bins = list(range(0, max(all_bin_indices) + 1))

# Save detailed mutation info
detailed_csv = os.path.join(output_dir, "detailed_mutation_positions.csv")
pd.DataFrame(detailed_mutations, columns=["Sample", "Position", "Bin_Index"]).to_csv(detailed_csv, index=False)

# Save binned mutation counts
bin_count_rows = []
for sample in sample_bin_counts:
    for bin_index in full_bins:
        start = bin_index * bin_size
        end = start + bin_size - 1
        count = sample_bin_counts[sample].get(bin_index, 0)
        bin_count_rows.append([sample, bin_index, start, end, count])

bin_counts_df = pd.DataFrame(bin_count_rows, columns=["Sample", "Bin_Index", "Bin_Start", "Bin_End", "Count"])
bin_counts_csv = os.path.join(output_dir, "mutation_counts_per_1000bp_bin_per_sample.csv")
bin_counts_df.to_csv(bin_counts_csv, index=False)

# Plot combined histogram with all samples
plt.figure(figsize=(14, 6))
colors = {'m1': 'blue', 'm2': 'green', 'm3': 'red'}

for sample in sorted(sample_bin_counts.keys()):
    counts = [sample_bin_counts[sample].get(b, 0) for b in full_bins]
    plt.plot(full_bins, counts, label=sample, color=colors.get(sample, None), marker='o')

plt.xlabel("Genome Position (binned every 1000bp)")
plt.ylabel("Mutation Count")
plt.title("Mutation Distribution per 1000bp bin")
plt.legend(title="Sample")
plt.grid(True)

# Clean Y-axis ticks
ax = plt.gca()
ax.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))

plt.tight_layout()
plot_path = os.path.join(output_dir, "mutation_distribution_3samples_histogram.png")
plt.savefig(plot_path)
plt.show()

# Export plot data
plot_data_csv = os.path.join(output_dir, "mutation_distribution_graph_data.csv")
bin_counts_df.to_csv(plot_data_csv, index=False)
