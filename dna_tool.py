# DNA to Protein Translation and Sequence Analysis Tool

# Input DNA sequence
dna = input("Enter DNA sequence: ").upper()

# Validate DNA sequence
valid_bases = ['A', 'T', 'G', 'C']

for base in dna:
    if base not in valid_bases:
        print("Invalid DNA sequence")
        exit()

# Nucleotide frequencies
a_count = dna.count('A')
t_count = dna.count('T')
g_count = dna.count('G')
c_count = dna.count('C')

# GC Content
gc_content = ((g_count + c_count) / len(dna)) * 100

# DNA to RNA transcription
rna = dna.replace("T", "U")

# Complement dictionary
complement = {
    'A': 'T',
    'T': 'A',
    'G': 'C',
    'C': 'G'
}

# Reverse complement
reverse_complement = ""

for base in reversed(dna):
    reverse_complement += complement[base]

# RNA Codon Table
codon_table = {
    "AUG": "Methionine",
    "UUU": "Phenylalanine",
    "UUC": "Phenylalanine",
    "UUA": "Leucine",
    "UUG": "Leucine",
    "UAA": "Stop",
    "UAG": "Stop",
    "UGA": "Stop"
}

# Protein translation
protein = []

for i in range(0, len(rna), 3):

    codon = rna[i:i+3]

    if len(codon) == 3:

        amino_acid = codon_table.get(codon, "Unknown")

        protein.append(amino_acid)

# Output
print("\n----- DNA Sequence Analysis -----")

print("\nDNA Sequence:", dna)

print("\nRNA Sequence:", rna)

print("\nNucleotide Frequencies")
print("A:", a_count)
print("T:", t_count)
print("G:", g_count)
print("C:", c_count)

print("\nGC Content:", round(gc_content, 2), "%")

print("\nReverse Complement:", reverse_complement)

print("\nProtein Sequence:")
print(" - ".join(protein))