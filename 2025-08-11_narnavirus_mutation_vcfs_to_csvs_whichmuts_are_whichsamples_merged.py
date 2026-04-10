# -*- coding: utf-8 -*-
"""
Created on Mon Aug 11 07:30:14 2025

@author: baehr
"""

import pandas as pd
import gzip
import os
import io  # <-- use io.StringIO instead of pd.compat.StringIO

input_dir = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\narnavirus_2025\each_line_mutation_count"
csv_files = []

for file in os.listdir(input_dir):
    if file.endswith(".vcf.gz"):
        file_path = os.path.join(input_dir, file)
        
        # Read .vcf.gz file, skip '##' header lines
        with gzip.open(file_path, 'rt') as f:
            lines = [line for line in f if not line.startswith("##")]
        
        df = pd.read_csv(io.StringIO(''.join(lines)), sep="\t")
        
        # Add origin file column
        df["origin_file"] = file
        
        # Save to CSV
        csv_path = file_path.replace(".vcf.gz", ".csv")
        df.to_csv(csv_path, index=False)
        csv_files.append(csv_path)

# Merge all CSVs
dfs = [pd.read_csv(f) for f in csv_files]
merged_df = pd.concat(dfs, ignore_index=True)

# Extract AF from "Sample1"
merged_df["AF"] = merged_df["Sample1"].str.split(":").str[2]

# Remove duplicate POS values
merged_df = merged_df[~merged_df["POS"].duplicated(keep=False)]

# Save merged CSV
merged_df.to_csv(os.path.join(input_dir, "merged_filtered.csv"), index=False)
