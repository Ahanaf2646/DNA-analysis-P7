# DNA Analysis - Enterobacteria Phage P7 (COI Gene)

A Python script that fetches and analyzes the **COI (coi)** gene from *Enterobacteria phage P7* using NCBI Entrez and Biopython.

The script downloads both the **protein sequence** and its corresponding **coding sequence (CDS)**, then performs basic sequence analysis including amino acid composition, physicochemical properties, nucleotide composition, GC content, and simple motif searching.

---

## Features

- Fetches protein sequence (`YP_009914590.1`) from NCBI
- Fetches the nucleotide coding sequence (CDS)
- Parses FASTA format cleanly
- Amino acid composition with percentage and visual bars
- Protein property analysis:
  - Hydrophobic residues
  - Charged residues
  - Aromatic residues
- Nucleotide composition and GC content
- Start and stop codon validation
- Simple motif search (hydrophobic stretches, leucine patterns)
- Educational comments throughout the code

---

## Requirements

- Python 3.8+
- Biopython

Install the required package:

```bash
pip install biopython



python coi_analysis.py


| Step | Description |
| 1 | Sets NCBI email (required by NCBI) |
| 2 | Fetches the protein sequence in FASTA format |
| 3 | Parses the sequence using Biopython's SeqIO |
| 4 | Calculates amino acid composition |
| 5 | Analyzes hydrophobic, charged, and aromatic residues |
| 6 | Fetches the coding sequence (DNA) |
| 7 | Calculates nucleotide composition and GC content |
| 8 | Checks start and stop codons |
| 9 | Searches for simple motifs in the protein |


| Field | Value |
| Gene ID | 58571887 |
| Gene Symbol | coi |
| Protein Accession | YP_009914590.1 |
| Protein Length | 69 amino acids |
| Organism | Enterobacteria phage P7 |
