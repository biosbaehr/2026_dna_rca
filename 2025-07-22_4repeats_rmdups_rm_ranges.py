# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 13:59:07 2025

@author: baehr
"""
input_file = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2026_cleanup_mutations_sonication\candidates-min3.tab"
output_file = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2026_cleanup_mutations_sonication\candidates-min3.filtered.tab"

# masked genomic regions (inclusive)
masked_regions = [
    (19860, 20120),
    (223901, 228767),
    (270331, 275096),
    (729708, 737736),
]

def in_masked_region(pos):
    return any(start <= pos <= end for start, end in masked_regions)

# Track seen entries
seen_dup_keys = set()   # columns 3–8 identical
seen_col6 = set()       # column 6 identical

with open(input_file, "r") as fin, open(output_file, "w") as fout:
    for line in fin:
        if not line.strip():
            continue

        fields = line.rstrip("\n").split("\t")

        # Rule 1: remove INS or DEL
        if fields[0] in {"INS", "DEL"}:
            continue

        try:
            # numeric columns before "Chromosome"
            first_val = int(fields[2])
            second_val = int(fields[3])

            # column 6 (1-based): genomic position
            col6_val = fields[5]
            chrom_pos = int(col6_val)

            # duplicate key: columns 3–8 (1-based)
            dup_key = tuple(fields[2:8])
        except (IndexError, ValueError):
            continue

        # Rule 2: low first value
        if first_val in {1, 2, 3, 4}:
            continue

        # Rule 3: values too close
        if abs(first_val - second_val) <= 4:
            continue

        # Rule 4: masked genomic regions
        if in_masked_region(chrom_pos):
            continue

        # Rule 5: remove duplicates based on columns 3–8
        if dup_key in seen_dup_keys:
            continue
        seen_dup_keys.add(dup_key)

        # Rule 6: only keep first occurrence of each column-6 value
        if col6_val in seen_col6:
            continue
        seen_col6.add(col6_val)

        fout.write(line)
