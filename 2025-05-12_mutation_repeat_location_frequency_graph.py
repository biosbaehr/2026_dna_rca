# -*- coding: utf-8 -*-
"""
Created on Mon May 12 18:04:25 2025

@author: baehr
"""

import csv
import matplotlib.pyplot as plt

# Path to your CSV file
input_csv = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\processed\first_number_counts.csv"

# Read the CSV into lists
first_numbers = []
counts = []

with open(input_csv, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        first_numbers.append(row["First_Number"])
        counts.append(int(row["Count"]))

# Plot
plt.figure(figsize=(12, 6))
plt.bar(first_numbers, counts, color='skyblue', edgecolor='black')
plt.xticks(rotation=90)  # Rotate x-axis labels if there are many
plt.xlabel("First Number from Original Line")
plt.ylabel("Count")
plt.title("Frequency of First Numbers in Mutation Records")
plt.tight_layout()

# Optional: Save the plot
output_plot = input_csv.replace(".csv", ".png")
plt.savefig(output_plot, dpi=300)

# Show plot
plt.show()