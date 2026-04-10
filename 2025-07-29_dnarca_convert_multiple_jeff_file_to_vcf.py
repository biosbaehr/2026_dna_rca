# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 12:06:41 2025

@author: baehr
"""

import pandas as pd
import os
import glob

# Set the folder path containing your 9 CSV files
input_folder = r"C:/Users/baehr/Downloads/2025-Run/2025-07-29"
output_folder = input_folder  # Save VCFs in same folder

# Find all CSV files in the folder
csv_files = glob.glob(os.path.join(input_folder, "*.csv"))

for csv_file in csv_files:
    # Extract base name for VCF output
    base_name = os.path.splitext(os.path.basename(csv_file))[0]
    vcf_file = os.path.join(output_folder, base_name + ".vcf")

    # Load the CSV
    df = pd.read_csv(csv_file)

    # Open and write the VCF file
    with open(vcf_file, "w") as vcf:
        vcf.write("##fileformat=VCFv4.2\n")
        vcf.write("##INFO=<ID=eType,Number=1,Type=String,Description=\"Event Type\">\n")
        vcf.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")

        for _, row in df.iterrows():
            chrom = row['seqnames']
            pos = row['start']
            ref = row['bFrom']
            alt = row['bTo']
            info = f"eType={row['eType']}"
            vcf.write(f"{chrom}\t{pos}\t.\t{ref}\t{alt}\t.\t.\t{info}\n")

    print(f"Saved: {vcf_file}")
