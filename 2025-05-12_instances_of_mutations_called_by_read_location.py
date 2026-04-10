# -*- coding: utf-8 -*-
"""
Created on Mon May 12 17:53:50 2025

@author: baehr
"""

import csv
from collections import Counter

input_csv = r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\processed\detailed_mutation_positions.csv"

first_number_counts = Counter()

with open(input_csv, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        original_line = row["Original_Line"]
        columns = original_line.split('\t')
        if len(columns) >= 3:
            first_number = columns[2]  # Assuming it's the third column in the original line
            first_number_counts[first_number] += 1

# Output the result
for number, count in sorted(first_number_counts.items(), key=lambda x: int(x[0])):
    print(f"{number}: {count}")

output_path = r"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_coverage_bias\mutation_calls_genome_distribution\processed\first_number_counts.csv"  # Update as needed

with open(output_path, 'w', newline='') as out_csv:
    writer = csv.writer(out_csv)
    writer.writerow(["First_Number", "Count"])
    for number, count in sorted(first_number_counts.items(), key=lambda x: int(x[0])):
        writer.writerow([number, count])
