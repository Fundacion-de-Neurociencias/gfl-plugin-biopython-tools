"""
Example usage of the BiopythonToolsPlugin
"""

from gfl_plugin_biopython_tools.plugin import BiopythonToolsPlugin

# Create plugin instance
plugin = BiopythonToolsPlugin()

# Example 1: Translate DNA to protein
dna_seq = "ATGCGATCG"
result = plugin.translate_dna({'dna_sequence': dna_seq})
print(f"DNA sequence: {dna_seq}")
print(f"Protein sequence: {result.get('protein_sequence', 'Error')}")
print()

# Example 2: Calculate GC content
result = plugin.gc_content({'dna_sequence': dna_seq})
print(f"DNA sequence: {dna_seq}")
print(f"GC content: {result.get('gc_content', 'Error'):.2f}%")