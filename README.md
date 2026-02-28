# gfl-plugin-biopython-tools

A GFL plugin wrapper for key Biopython functionalities.

## Description

This plugin provides a wrapper for Biopython functions to be used within the GeneForgeLang ecosystem. It exposes key bioinformatics functionalities as GFL plugin methods.

## Installation

```bash
pip install gfl-plugin-biopython-tools
```

## Usage

After installation, the plugin will be automatically discovered by GFL through entry points.

### Methods

1. `translate_dna(params)`: Translates a DNA sequence to a protein sequence
   - Input: `{'dna_sequence': 'ATGCGATCG'}` 
   - Output: `{'protein_sequence': 'MRS'}`

2. `gc_content(params)`: Calculates the GC content percentage of a DNA sequence
   - Input: `{'dna_sequence': 'ATGCGATCG'}` 
   - Output: `{'gc_content': 55.56}`

## Requirements

- Python >= 3.8
- biopython >= 1.78
- gfl-core (for PluginBase class)

## Development

To install in development mode:

```bash
pip install -e .
```