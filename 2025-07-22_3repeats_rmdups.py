# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 11:13:13 2025

@author: baehr
"""

import pandas as pd

# Load the data
input_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_3rep_parsed_good_mutations_merged_CLEANED_samples.csv"
output_file = r"C:\Users\baehr\Downloads\2025-Run\2025-07-23_DNARCA_unique_start_rows.csv"

# Read CSV
df = pd.read_csv(input_file)

# Drop duplicates based on 'start', keeping the first occurrence
df_unique = df.drop_duplicates(subset='start', keep='first')

# Write the result to a new CSV file
df_unique.to_csv(output_file, index=False)

print(f"Filtered file saved to: {output_file}")
