# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 13:44:50 2025

@author: baehr
"""

import pandas as pd
import glob
import os

# Directory and pattern
directory = r"C:\Users\baehr\Downloads\2025-Run"
pattern = os.path.join(directory, "*min4-mutations*.csv")

# Find all matching files
csv_files = glob.glob(pattern)

# Read, label, and collect DataFrames
df_list = []
for file in csv_files:
    df = pd.read_csv(file)
    df['source_file'] = os.path.basename(file)  # Just the filename, not full path
    df_list.append(df)

# Combine all into one
merged_df = pd.concat(df_list, ignore_index=True)

# Save to CSV
output_file = os.path.join(directory, "merged_min4_mutations_with_source.csv")
merged_df.to_csv(output_file, index=False)

print(f"Merged file with source tracking saved to: {output_file}")
