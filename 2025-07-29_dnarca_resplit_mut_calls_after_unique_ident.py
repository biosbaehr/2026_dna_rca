# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 11:54:20 2025

@author: baehr
"""

import pandas as pd

# File path
input_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_3rep_unique_start_rows.csv"

# Read the CSV
df = pd.read_csv(input_file)

# Group by the 'source_file' column and save each group to its own CSV
for source_file, group in df.groupby('sample'):
    # Clean filename: remove slashes or illegal characters
    clean_name = source_file.replace('/', '_').replace('\\', '_')
    output_path = fr"C:\Users\baehr\Downloads\2025-Run\split_{clean_name}"
    group.to_csv(output_path, index=False)

    print(f"Saved {len(group)} rows to {output_path}")
