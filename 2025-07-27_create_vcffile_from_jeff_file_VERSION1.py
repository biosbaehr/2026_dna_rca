# -*- coding: utf-8 -*-
"""
Created on Fri Feb  7 22:33:14 2025

@author: baehr
"""

import pandas as pd

# Load the CSV file"C:\Users\baehr\Downloads\2025-Run\merged_min4_filtered_unique.csv"
csv_file = r"C:/Users/baehr/Downloads/2025-Run/merged_min4_filtered_unique.csv"
df = pd.read_csv(csv_file, sep=",")  # Adjust delimiter if needed

# Open the output VCF file
vcf_file = r"C:/Users/baehr/Downloads/2025-Run/2025-07-27_DNARCA_4rep_unique.vcf"
with open(vcf_file, "w") as vcf:
    # Write VCF headers
    vcf.write("##fileformat=VCFv4.2\n")
    vcf.write("##INFO=<ID=eType,Number=1,Type=String,Description=\"Event Type\">\n")
    vcf.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")

    # Iterate through CSV rows and convert to VCF format
    for _, row in df.iterrows():
        chrom = row['seqnames']
        pos = row['start']
        ref = row['bFrom']
        alt = row['bTo']
        info = f"eType={row['eType']}"
        
        # Write VCF row
        vcf.write(f"{chrom}\t{pos}\t.\t{ref}\t{alt}\t.\t.\t{info}\n")

print(f"VCF file saved as {vcf_file}")