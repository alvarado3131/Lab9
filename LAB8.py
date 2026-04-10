"""
Purpose: Analyze a DNA sequence by calculating its length, counting nucleotides, and finding TATA sequences
Name: Litzy Alvarado
Date: April 2026
"""

# DNA sequence
dna = "ATGCTATAGCTATAAACTG"

# Length of DNA
length = len(dna)
print("Length:", length)
    
# Count nucleotides
count_A = dna.count("A")
count_T = dna.count("T")
count_G = dna.count("G")
count_C = dna.count("C")
    
print("A:", count_A)
print("T:", count_T)
print("G:", count_G)
print("C:", count_C)
    

# TATA sequence
if "TATA" in dna:
    print("TATA sequence found")
