# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 11:18:33 2025

@author: baehr
"""

import pandas as pd

# File paths
input_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_unique_start_rows.csv"
output_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_mutation_counts_by_sample.csv"

# Load data
df = pd.read_csv(input_file)

# Group by sample, bFrom, and bTo, then count occurrences
mutation_counts = (
    df.groupby(['sample', 'bFrom', 'bTo'])
    .size()
    .reset_index(name='count')
    .sort_values(by=['sample', 'count'], ascending=[True, False])
)

# Save to CSV
mutation_counts.to_csv(output_file, index=False)

print(f"Mutation counts saved to: {output_file}")
