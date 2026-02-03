# -*- coding: utf-8 -*-
"""
Created on Fri Mar 21 11:19:36 2025

@author: baehr
"""

import random
import csv
import os

# Set the working directory "C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_mut_sims\25-07-26\DNARCA_4reps\genome.fasta"
base_dir = r"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025_dna_rca_mut_sims\25-07-26\DNARCA_4reps"

# Ensure directory exists
if not os.path.exists(base_dir):
    os.makedirs(base_dir)

# Define file paths
fasta_file = os.path.join(base_dir, "genome.fasta")
spectrum_file = os.path.join(base_dir, "mutation_spectrum.csv")
output_fasta_template = os.path.join(base_dir, "DNARCA_4reps_mutated_genome_run_{}.fasta")
output_vcf_template = os.path.join(base_dir, "DNARCA_4reps_mutations_run_{}.vcf")

# Function to read genome sequence from FASTA file
def read_fasta(fasta_file):
    if not os.path.exists(fasta_file):
        raise FileNotFoundError(f"FASTA file not found: {fasta_file}")
    with open(fasta_file, 'r') as f:
        lines = f.readlines()
    header = lines[0].strip().split()[0][1:]  # Extract genome identifier
    sequence = ''.join([line.strip() for line in lines if not line.startswith(">")])  # Ignore header
    return header, sequence

# Function to load unfolded mutation spectrum from CSV
def load_mutation_spectrum(csv_file):
    spectrum = {"A": {}, "T": {}, "C": {}, "G": {}}
    with open(csv_file, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            original, mutated = row[0].split(">")
            probability = float(row[1])
            spectrum[original][mutated] = probability
    return spectrum

# Function to mutate a base based on spectrum probabilities
def mutate_base(original_base, spectrum):
    if original_base not in spectrum or not spectrum[original_base]:
        return original_base  # No mutation possible
    mutations, probabilities = zip(*spectrum[original_base].items())
    return random.choices(mutations, weights=probabilities)[0]

# Function to mutate genome with 536 mutations following spectrum
def mutate_genome(sequence, spectrum, num_mutations=16):
    sequence = list(sequence)
    genome_length = len(sequence)
    mutation_positions = random.sample(range(genome_length), num_mutations)
    mutations = []
    for pos in mutation_positions:
        original_base = sequence[pos]
        mutated_base = mutate_base(original_base, spectrum)
        if mutated_base != original_base:
            sequence[pos] = mutated_base
            mutations.append((pos + 1, original_base, mutated_base))
    return ''.join(sequence), mutations

# Function to write mutations in VCF format
def write_vcf(mutations, genome_id, output_vcf):
    with open(output_vcf, 'w') as f:
        f.write("##fileformat=VCFv4.2\n")
        f.write("##source=MutationSimulator\n")
        f.write(f"##reference={genome_id}\n")
        f.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")
        for pos, orig, mut in mutations:
            f.write(f"{genome_id}\t{pos}\t.\t{orig}\t{mut}\t.\t.\t.\n")

# Main execution
genome_id, original_sequence = read_fasta(fasta_file)
mutation_spectrum = load_mutation_spectrum(spectrum_file)

for run in range(1, 51):
    mutated_sequence, mutation_list = mutate_genome(original_sequence, mutation_spectrum)
    output_fasta = output_fasta_template.format(run)
    output_vcf = output_vcf_template.format(run)
    
    # Save mutated genome
    with open(output_fasta, "w") as f:
        f.write(f">{genome_id}_mutated_run_{run}\n")
        for i in range(0, len(mutated_sequence), 60):
            f.write(mutated_sequence[i:i+60] + "\n")
    
    # Save mutation details
    write_vcf(mutation_list, genome_id, output_vcf)
    
    print(f"Run {run}: Mutated genome saved to {output_fasta}")
    print(f"Run {run}: Mutation VCF saved to {output_vcf}")
