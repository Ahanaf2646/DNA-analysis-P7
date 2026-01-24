from Bio import Entrez, SeqIO
from io import StringIO

# ============================================================================
# STEP 1: Set up NCBI authentication
# ============================================================================
# NCBI requires an email to track API usage and contact you if there's an issue
Entrez.email = "ahanaf2646@gmail.com"

import ssl
ssl._create_default_https_context = ssl._create_unverified_context

# ============================================================================
# STEP 2: Define function to fetch sequence data from NCBI
# ============================================================================
def fetch_sequence(accession, database="protein"):
    """
    Fetches protein/DNA/RNA sequence from NCBI databases.
    
    Parameters:
    - accession: The ID number (like "YP_009914590.1" for COI protein)
    - database: Which NCBI database to search ("protein", "nucleotide", "gene")
    
    What happens inside:
    1. Entrez.efetch() sends a request to NCBI servers
    2. We specify we want FASTA format (a standard sequence format)
    3. We read the response and close the connection
    """
    try:
        print(f"Connecting to NCBI {database} database...")
        handle = Entrez.efetch(
            db=database,           # Which database (protein, nucleotide, gene, etc.)
            id=accession,          # The accession number
            rettype="fasta",       # Return format (FASTA is standard for sequences)
            retmode="text"         # Text mode (not XML or other formats)
        )
        data = handle.read()       # Download the actual sequence data
        handle.close()             # Close connection to be polite to NCBI servers
        return data
    except Exception as e:
        print(f"❌ Error fetching sequence: {e}")
        return None

def fetch_coding_sequence(accession):
    """
    Fetches the nucleotide coding sequence for a protein.
    This gets the DNA sequence that codes for the protein.
    """
    try:
        print(f"Fetching coding sequence (CDS) for protein...")
        handle = Entrez.efetch(
            db="protein",
            id=accession,
            rettype="fasta_cds_na",  # Get nucleotide CDS
            retmode="text"
        )
        data = handle.read()
        handle.close()
        return data
    except Exception as e:
        print(f"❌ Error fetching coding sequence: {e}")
        return None

# ============================================================================
# STEP 3: Set the accession number for COI gene
# ============================================================================
# For COI gene from Enterobacteria phage P7:
# 
# Gene Information:
# - Gene ID: 58571887
# - Symbol: coi
# - Protein Accession: YP_009914590.1 (this is what we'll use)
# - Length: 69 amino acids
# - Protein Name: coi
# - Organism: Enterobacteria phage P7

protein_accession = "YP_009914590.1"  # COI protein from phage P7
gene_id = "58571887"
gene_symbol = "coi"

print("="*70)
print("COI GENE ANALYSIS - ENTEROBACTERIA PHAGE P7")
print("="*70)
print(f"Gene ID:     {gene_id}")
print(f"Gene Symbol: {gene_symbol}")
print(f"Protein:     {protein_accession}")
print(f"Expected Length: 69 amino acids")
print(f"Python Version: 3.12 Compatible")
print("="*70)

# ============================================================================
# STEP 4: Download the PROTEIN sequence from NCBI
# ============================================================================
print(f"\n{'ANALYZING PROTEIN SEQUENCE':^70}")
print("="*70)

fasta_data = fetch_sequence(protein_accession, database="protein")

if not fasta_data:
    print("Failed to download protein sequence. Check your internet or accession number.")
    exit()

# ============================================================================
# STEP 5: Parse the FASTA format
# ============================================================================
# FASTA format looks like:
# >YP_009914590.1 Description here
# MKTLILAVAA...
# AILGSYFKLC...
#
# SeqIO.read() parses this into a structured object

print("✓ Protein download successful!")
print("\nRaw FASTA preview:")
print("-" * 70)
print(fasta_data[:300])
print("...")
print("-" * 70)

protein_record = SeqIO.read(StringIO(fasta_data), "fasta")
protein_sequence = str(protein_record.seq)  # Convert to regular Python string

# ============================================================================
# STEP 6: Display protein information
# ============================================================================
print(f"\n{'PROTEIN SEQUENCE INFORMATION':^70}")
print("=" * 70)
print(f"ID:          {protein_record.id}")
print(f"Description: {protein_record.description}")
print(f"Length:      {len(protein_sequence)} amino acids")
print()
print("Full protein sequence:")
print(protein_sequence)
print()

# ============================================================================
# STEP 7: Analyze amino acid composition
# ============================================================================
# Proteins are made of 20 different amino acids
# Each has a single letter code (like M for Methionine, K for Lysine)

amino_acids = 'ACDEFGHIKLMNPQRSTVWY'
aa_counts = {}

for aa in amino_acids:
    count = protein_sequence.count(aa)
    if count > 0:
        aa_counts[aa] = count

# Sort by count (most common first)
sorted_aa = sorted(aa_counts.items(), key=lambda x: x[1], reverse=True)

total_aa = len(protein_sequence)

print(f"{'AMINO ACID COMPOSITION':^70}")
print("=" * 70)
print(f"{'AA':<4} {'Count':<8} {'Percentage':<12} {'Bar'}")
print("-" * 70)

for aa, count in sorted_aa:
    percentage = (count / total_aa) * 100
    bar = "█" * int(percentage * 2)
    print(f"{aa:<4} {count:<8} {percentage:>6.2f}%      {bar}")

# ============================================================================
# STEP 8: Analyze protein properties
# ============================================================================
print(f"\n{'PROTEIN PROPERTIES':^70}")
print("=" * 70)

# Count hydrophobic amino acids (I, L, V, M, F, W, A)
hydrophobic = sum([protein_sequence.count(aa) for aa in 'ILVMFWA'])
hydrophobic_percent = (hydrophobic / total_aa) * 100

# Count charged amino acids (R, K, D, E)
charged = sum([protein_sequence.count(aa) for aa in 'RKDE'])
charged_percent = (charged / total_aa) * 100

# Count aromatic amino acids (F, Y, W)
aromatic = sum([protein_sequence.count(aa) for aa in 'FYW'])
aromatic_percent = (aromatic / total_aa) * 100

print(f"Hydrophobic residues: {hydrophobic} ({hydrophobic_percent:.1f}%)")
print(f"Charged residues:     {charged} ({charged_percent:.1f}%)")
print(f"Aromatic residues:    {aromatic} ({aromatic_percent:.1f}%)")

# Check for start methionine
if protein_sequence[0] == 'M':
    print(f"\n✓ Protein starts with Methionine (M) - typical for most proteins")
else:
    print(f"\n⚠ Protein starts with {protein_sequence[0]} - unusual (most start with M)")

# ============================================================================
# STEP 9: Download and analyze the CODING SEQUENCE (DNA)
# ============================================================================
print(f"\n{'ANALYZING CODING SEQUENCE (DNA)':^70}")
print("="*70)

cds_data = fetch_coding_sequence(protein_accession)

if cds_data and len(cds_data.strip()) > 0:
    print("✓ Coding sequence download successful!")
    
    cds_record = SeqIO.read(StringIO(cds_data), "fasta")
    dna_sequence = str(cds_record.seq)
    
    print(f"\nCoding sequence length: {len(dna_sequence)} nucleotides")
    print(f"Expected length (69 aa × 3): {69 * 3} nucleotides")
    
    # Count nucleotides
    nucleotide_counts = {
        'A': dna_sequence.count('A'),
        'T': dna_sequence.count('T'),
        'G': dna_sequence.count('G'),
        'C': dna_sequence.count('C')
    }
    
    total_nt = sum(nucleotide_counts.values())
    
    print(f"\n{'NUCLEOTIDE COMPOSITION':^70}")
    print("=" * 70)
    for base, count in nucleotide_counts.items():
        percentage = (count / total_nt) * 100
        bar = "█" * int(percentage / 2)
        print(f"{base}: {count:6,} ({percentage:5.2f}%)  {bar}")
    
    # Calculate GC content
    gc_content = ((nucleotide_counts['G'] + nucleotide_counts['C']) / total_nt) * 100
    print(f"\nGC Content: {gc_content:.2f}%")
    
    # Find start and stop codons
    print(f"\n{'CODON ANALYSIS':^70}")
    print("=" * 70)
    
    start_codon = dna_sequence[:3]
    stop_codon = dna_sequence[-3:]
    
    print(f"Start codon: {start_codon}", end="")
    if start_codon == "ATG":
        print(" ✓ (Standard start codon)")
    else:
        print(f" ⚠ (Non-standard, ATG is typical)")
    
    print(f"Stop codon:  {stop_codon}", end="")
    if stop_codon in ["TAA", "TAG", "TGA"]:
        print(" ✓ (Valid stop codon)")
    else:
        print(f" ⚠ (Not a standard stop codon)")
    
    # Show first and last codons
    print(f"\nFirst 10 codons:")
    for i in range(0, min(30, len(dna_sequence)), 3):
        codon = dna_sequence[i:i+3]
        print(f"{codon}", end=" ")
    
    print(f"\n\nLast 10 codons:")
    start_pos = max(0, len(dna_sequence) - 30)
    for i in range(start_pos, len(dna_sequence), 3):
        codon = dna_sequence[i:i+3]
        print(f"{codon}", end=" ")
    print()
    
    # Display the full DNA sequence
    print(f"\n{'FULL CODING SEQUENCE':^70}")
    print("=" * 70)
    print(dna_sequence)
    
else:
    print("⚠ Coding sequence not available for this protein.")
    print("This is common for some entries. The protein sequence is still valid.")

# ============================================================================
# STEP 10: Find specific motifs in protein
# ============================================================================
print(f"\n{'MOTIF SEARCH IN PROTEIN':^70}")
print("=" * 70)

# Search for common motifs
motifs = {
    "Transmembrane signature": "LL",
    "Hydrophobic stretch": "LLLL",
    "Leucine zipper": "L" * 3,
}

for motif_name, motif_seq in motifs.items():
    positions = []
    for i in range(len(protein_sequence) - len(motif_seq) + 1):
        if protein_sequence[i:i+len(motif_seq)] == motif_seq:
            positions.append(i)
    
    if positions:
        print(f"\n{motif_name} ({motif_seq}):")
        print(f"  Found at positions: {positions}")
        print(f"  Total occurrences: {len(positions)}")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE!")
print("=" * 70)
print("\nSummary:")
print(f"  - Protein: {len(protein_sequence)} amino acids")
if cds_data and len(cds_data.strip()) > 0:
    print(f"  - Coding sequence: {len(dna_sequence)} nucleotides")
    print(f"  - GC content: {gc_content:.2f}%")
print(f"  - Most common amino acid: {sorted_aa[0][0]} ({sorted_aa[0][1]} occurrences)")
print("=" * 70)
