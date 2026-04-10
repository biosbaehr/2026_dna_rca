# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 19:36:03 2026

@author: baehr
"""

import csv
from collections import Counter

input_file = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2026_cleanup_mutations_sonication\candidates-min3.tab"
output_csv = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2026_cleanup_mutations_sonication\base_substitution_counts.csv"

masked_regions = [
    (19860, 20120),
    (223901, 228767),
    (270331, 275096),
    (729708, 737736),
]

def in_masked_region(pos):
    return any(start <= pos <= end for start, end in masked_regions)

seen_dup_keys = set()
seen_col6 = set()
mutation_counts = Counter()

with open(input_file, "r") as fin:
    for line in fin:
        if not line.strip():
            continue

        fields = line.rstrip("\n").split("\t")

        # remove INS / DEL
        if fields[0] in {"INS", "DEL"}:
            continue

        try:
            first_val = int(fields[2])
            second_val = int(fields[3])
            chrom_pos = int(fields[5])

            ref_base = fields[6]
            alt_base = fields[7]

            dup_key = tuple(fields[2:8])
        except (IndexError, ValueError):
            continue

        if first_val in {1, 2, 3, 4}:
            continue
        if abs(first_val - second_val) <= 4:
            continue
        if in_masked_region(chrom_pos):
            continue
        if dup_key in seen_dup_keys:
            continue
        seen_dup_keys.add(dup_key)
        if fields[5] in seen_col6:
            continue
        seen_col6.add(fields[5])

        # count base substitution
        if ref_base != alt_base:
            mutation_counts[f"{ref_base}>{alt_base}"] += 1

# write CSV
with open(output_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["mutation_type", "count"])
    for mut in sorted(mutation_counts):
        writer.writerow([mut, mutation_counts[mut]])
