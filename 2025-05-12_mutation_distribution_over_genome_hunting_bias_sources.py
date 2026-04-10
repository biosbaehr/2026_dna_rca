# -*- coding: utf-8 -*-
"""
Created on Mon Apr 14 19:16:19 2025

@author: baehr
"""

import os
from collections import defaultdict
import matplotlib.pyplot as plt
import csv
import matplotlib.ticker as ticker  # Add this at the top if it's not already


detailed_mutations = []  # To store (sample, position, bin_index, original_line)

# Step 0: Input files and bin setup
input_files = [
    r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\m1-1212_mutation_candidates-min3.tab",
    r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\m2-1212_mutation_candidates_min3.tab",
    r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\m3-1212_mutation_candidates_min3.tab"
]

output_dir = r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\processed"
os.makedirs(output_dir, exist_ok=True)

bin_size = 1000
all_positions = []

# Step 1: Filter each file and collect unique mutation positions
for input_path in input_files:
    seen_positions = set()
    filtered_lines = []
    
    with open(input_path, 'r') as infile:
        for line in infile:
            columns = line.strip().split('\t')
            if len(columns) < 6:
                continue
            if columns[0] in ("INS", "DEL"):
                continue
            try:
                pos = int(columns[5])
            except ValueError:
                continue
            if pos not in seen_positions:
                seen_positions.add(pos)
                filtered_lines.append(line)
                all_positions.append(pos)

                sample_name = os.path.basename(input_path)
                bin_index = pos // bin_size
                detailed_mutations.append([sample_name, pos, bin_index, line.strip()])

    
    # Save the filtered version of this file (optional)
    base_name = os.path.basename(input_path).replace(".tab", "_filtered_unique.tab")
    filtered_path = os.path.join(output_dir, base_name)
    with open(filtered_path, 'w') as out:
        out.writelines(filtered_lines)

# Step 2: Bin all collected positions
bin_counts = defaultdict(int)
for pos in all_positions:
    bin_index = pos // bin_size
    bin_counts[bin_index] += 1
   


# Ensure all bins between 0 and max bin index are included, even if zero
max_position = max(all_positions)
max_bin_index = max_position // bin_size
full_bins = list(range(0, max_bin_index + 1))

# Step 2.5: Save bin counts to CSV
csv_path = os.path.join(output_dir, "mutation_counts_per_1000bp_bin.csv")
with open(csv_path, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Bin_Start", "Bin_End", "Count"])  # header
    for bin_index in full_bins:
        start = bin_index * bin_size
        end = start + bin_size - 1
        count = bin_counts[bin_index]
        writer.writerow([start, end, count])
        
# Step 2.6: Save detailed mutation info to CSV
detailed_csv_path = os.path.join(output_dir, "detailed_mutation_positions.csv")
with open(detailed_csv_path, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sample", "Position", "Bin_Index", "Original_Line"])  # Header
    writer.writerows(detailed_mutations)



# Step 3: Plot histogram including empty bins
counts = [bin_counts[i] for i in full_bins]

plt.figure(figsize=(14, 6))
plt.bar(range(len(full_bins)), counts, width=1.0, edgecolor='black')
plt.xlabel("Binned E. coli genome")  # Updated X-axis label
plt.ylabel("Mutation Count")
plt.title("Mutation Distribution Across Genome (1000bp bins)")

# Force Y-axis to show ticks at intervals of 1 or 2
ax = plt.gca()
ax.yaxis.set_major_locator(ticker.MultipleLocator(1))  # For steps of 1
# If you prefer steps of 2 instead, use:
# ax.yaxis.set_major_locator(ticker.MultipleLocator(2))

plt.tight_layout()
plt.show()

# Optional: also save the plot
plot_path = os.path.join(output_dir, "mutation_distribution_histogram.png")
plt.savefig(plot_path)

# Step 4: Export X (bin index) and Y (mutation count) used in the graph to CSV
plot_data_csv_path = os.path.join(output_dir, "mutation_distribution_graph_data.csv")
with open(plot_data_csv_path, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Bin_Index", "Mutation_Count"])  # Header
    for i, count in enumerate(counts):
        writer.writerow([i, count])